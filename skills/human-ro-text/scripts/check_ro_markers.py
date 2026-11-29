#!/usr/bin/env python3
"""Scan a Romanian (or Russian/English) text for common AI-writing markers.

Usage: python3 check_ro_markers.py FILE [FILE ...]
Supports .docx, .pptx, .txt, .md. Prints each hit with its location and a hint.
Exit code is 0 always; this is an aid for rewriting, not a pass/fail test.
"""
import re
import sys
from pathlib import Path

# (regex, hint) – case-insensitive, matched on normalized text
MARKERS = [
    # Romanian – inflated significance
    (r"joac[ăa] un rol (crucial|esen[țţt]ial|vital|cheie|important|pivotal|major)", "spune direct ce a făcut / „contează”"),
    (r"(reprezint[ăa]|st[ăa]) (o )?m[ăa]rturie", "formulare umflată – descrie faptul"),
    (r"amprent[ăa] de ne[șş]ters", "clișeu"),
    (r"profund [îi]nr[ăa]d[ăa]cinat", "clișeu"),
    (r"punct de cotitur[ăa]", "clișeu – spune ce s-a schimbat concret"),
    (r"piatr[ăa] de hotar", "clișeu"),
    (r"(a|au) pus bazele", "verifică – adesea clișeu"),
    (r"peisaj(ul)? .{0,30}(evolu[țţ]ie|schimbare)", "„peisaj în continuă evoluție” – clișeu"),
    (r"tapiserie", "metaforă tipic AI"),
    (r"subliniaz[ăa] importan[țţ]a", "umflat"),
    (r"reflect[ăa] tendin[țţ]e", "umflat"),
    # promotional
    (r"se m[âa]ndre[șş]te cu", "limbaj promoțional"),
    (r"\bvibrant", "limbaj promoțional"),
    (r"bogat(ul)? patrimoniu", "limbaj promoțional"),
    (r"[îi]n inima (ora[șş]ului|[țţ][ăa]rii|regiunii)", "limbaj de broșură"),
    (r"de neratat", "limbaj promoțional"),
    (r"\brevolu[țţ]ionar", "verifică – adesea exagerat"),
    # gerund tails
    (r", (subliniind|eviden[țţ]iind|contribuind la|reflect[âa]nd|promov[âa]nd|consolid[âa]nd|asigur[âa]nd|demonstr[âa]nd)\b", "gerunziu „interpretativ” la final – fă o propoziție separată"),
    # vocabulary
    (r"\bmai mult dec[âa]t at[âa]t\b", "conector de umplutură"),
    (r"\b(s[ăa] )?(aprofund[ăa]m|explor[ăa]m)\b", "vocabular de chatbot"),
    (r"\bholistic", "vocabular de chatbot"),
    (r"\bsinergi", "vocabular de chatbot"),
    (r"\bmultifa[țţ]etat", "vocabular de chatbot"),
    (r"complex[ăa]? [șş]i nuan[țţ]at", "vocabular de chatbot"),
    # copula avoidance
    (r"\b(constituie|reprezint[ăa]|serve[șş]te drept|se remarc[ăa] prin|dispune de|se caracterizeaz[ăa] prin)\b", "poate „este / are”?"),
    # parallelisms
    (r"\bnu (doar|numai)\b.{0,80}\bci [șş]i\b", "„nu doar…, ci și…” – nu repeta"),
    (r"nu este vorba (doar|numai) de", "paralelism negativ"),
    # ranges
    (r"\bde la [^.;:]{3,40} p[âa]n[ăa] la [^.;:]{3,40}", "„de la… până la…” – numește concret (verifică dacă e interval real)"),
    # vague attribution
    (r"\b(exper[țţ]ii|speciali[șş]tii|observatorii|unii critici) (afirm[ăa]|consider[ăa]|sus[țţ]in|remarc[ăa])", "cine anume? numește sursa"),
    (r"numeroase studii (arat[ăa]|demonstreaz[ăa])", "ce studii? numește sursa"),
    # template sections
    (r"se confrunt[ăa] cu o serie de provoc[ăa]ri", "secțiune-șablon"),
    (r"[îi]n (ciuda|pofida) acestor provoc[ăa]ri", "secțiune-șablon"),
    (r"perspective de viitor", "secțiune-șablon"),
    # filler intros / summaries
    (r"este important de (men[țţ]ionat|subliniat|remarcat)", "șterge – spune direct"),
    (r"merit[ăa] (men[țţ]ionat|subliniat)", "șterge – spune direct"),
    (r"trebuie (remarcat|men[țţ]ionat) (c[ăa]|faptul)", "șterge – spune direct"),
    (r"\b[îi]n (concluzie|rezumat)\b", "doar în secțiunea finală"),
    (r"a[șş]adar,? putem (afirma|concluziona)", "rezumat de umplutură"),
    (r"per ansamblu", "rezumat de umplutură"),
    # modern world
    (r"[îi]n (lumea de azi|era digital[ăa]|societatea contemporan[ăa]|contextul actual|zilele noastre)", "clișeu – „azi”, „acum” sau un an concret"),
    # calques
    (r"\bface sens\b", "calc – „are sens”"),
    (r"\badres(a|eaz[ăa]) (o |aceast[ăa] )?problem", "calc – „rezolvă / abordează”"),
    (r"la finalul zilei", "calc – „până la urmă”"),
    (r"\b[îi]n termeni de\b", "calc – „în privința / ca”"),
    # chatbot leftovers
    (r"\b(desigur!|iat[ăa] textul|sper c[ăa] (v[ăa] )?este de folos|dac[ăa] dori[țţ]i, pot|spune[țţ]i-mi dac[ăa])", "rest de conversație cu chatbot – șterge"),
    (r"\[(introduce[țţ]i|sursa|nume)[^\]]*\]", "șablon necompletat"),
    (r"utm_source=chatgpt|oaicite|contentreference|turn0search", "resturi de chatbot în link"),
    # Russian
    (r"важно отметить|стоит (отметить|подчеркнуть)", "RU: убрать вводную"),
    (r"игра(ет|ют) ключевую роль", "RU: клише"),
    (r"неотъемлемой частью", "RU: клише"),
    (r"в современном мире|в наше время|в эпоху цифровизации", "RU: клише"),
    (r"таким образом, можно сделать вывод", "RU: клише"),
    (r"давайте разбер[её]мся|погрузимся", "RU: тон чат-бота"),
    # English
    (r"\bdelve|\btapestry|\btestament to|\bpivotal|\bunderscore|it'?s important to note|plays a (vital|crucial|key) role", "EN: chatbot vocabulary"),
]

TYPO = [
    (r"\"[^\"\n]{1,200}\"", "ghilimele englezești – folosește „…”"),
    (r"«[^»\n]{1,200}»", "ghilimele franțuzești – folosește „…”"),
    (r"—", "linie lungă (em dash) – folosește „ – ” sau virgulă"),
    (r"\b\d+\.\d+ ?%", "zecimale cu punct – în română cu virgulă (9,2%)"),
    (r", [șş]i\b", "virgulă înainte de „și” (Oxford comma) – de obicei se omite"),
]


def read_units(path: Path):
    """Yield (location, text) pairs."""
    suf = path.suffix.lower()
    if suf == ".docx":
        from docx import Document
        doc = Document(str(path))
        for i, p in enumerate(doc.paragraphs, 1):
            if p.text.strip():
                yield f"paragraf {i}", p.text
        for t, table in enumerate(doc.tables, 1):
            for r, row in enumerate(table.rows, 1):
                for c, cell in enumerate(row.cells, 1):
                    if cell.text.strip():
                        yield f"tabel {t} r{r}c{c}", cell.text
    elif suf == ".pptx":
        from pptx import Presentation
        prs = Presentation(str(path))
        for s, slide in enumerate(prs.slides, 1):
            def walk(shapes):
                for sh in shapes:
                    if sh.shape_type == 6:
                        yield from walk(sh.shapes)
                    elif sh.has_text_frame and sh.text_frame.text.strip():
                        yield sh.text_frame.text
                    elif getattr(sh, "has_table", False) and sh.has_table:
                        for row in sh.table.rows:
                            for cell in row.cells:
                                if cell.text.strip():
                                    yield cell.text
            for txt in walk(slide.shapes):
                yield f"slide {s}", txt
            if slide.has_notes_slide:
                n = slide.notes_slide.notes_text_frame.text
                if n.strip():
                    yield f"slide {s} (note)", n
    else:
        for i, line in enumerate(path.read_text(encoding="utf-8", errors="replace").splitlines(), 1):
            if line.strip():
                yield f"linia {i}", line


def main(files):
    total = 0
    for f in files:
        path = Path(f)
        print(f"== {path}")
        hits = 0
        for loc, text in read_units(path):
            for group, rules in (("stil", MARKERS), ("tipografie", TYPO)):
                for rx, hint in rules:
                    for m in re.finditer(rx, text, flags=re.IGNORECASE):
                        frag = m.group(0)
                        if len(frag) > 70:
                            frag = frag[:67] + "..."
                        print(f"  [{loc}] ({group}) «{frag}» → {hint}")
                        hits += 1
        print(f"  total: {hits} potențiale semne\n")
        total += hits
    if total == 0:
        print("Nu s-au găsit semne evidente. Citește totuși textul cu voce tare – ritmul contează cel mai mult.")


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print(__doc__)
        sys.exit(0)
    main(sys.argv[1:])
