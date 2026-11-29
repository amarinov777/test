---
name: human-ro-text
description: Write or rewrite Romanian text so it reads like a real student wrote it, not a chatbot – natural rhythm, no AI clichés („joacă un rol crucial”, „în era digitală”, „este important de menționat”), Romanian typography and a Moldovan/UTM student voice. Use this skill whenever you write any Romanian prose for the user – referate, eseuri, rapoarte de laborator, text de slide-uri, discursuri/doclade, concluzii, e-mailuri către profesori – even if they don't ask for it explicitly, and whenever the user asks to „очеловечить” a text, make it „не как ИИ”, „să sune natural/uman”, or types /human-ro-text. Also use it to review an existing Romanian .docx/.pptx/.txt for AI-sounding phrasing.
---

# Human-sounding Romanian text

The user is a student at the Technical University of Moldova (UTM, Chișinău). They hand in referate, presentations and speeches in Romanian and want them to read like their own work: clear, a bit informal where appropriate, without the polished, formulaic sound of chatbot text. This skill captures everything we worked out about how AI-written Romanian sounds and how to avoid it, so the user never has to explain it again.

Two honest limits, which you should mention briefly (one line) when you hand over a text:
- No style guarantees a pass on AI detectors – they are unreliable and also flag human text.
- The text becomes truly theirs when they read it, change a few things in their own words and add a personal example. That also prepares them for the teacher's questions.

## Workflow

1. **Write the content first, plainly.** Get the facts and the argument right (sources, dates, numbers). Style never replaces substance; vague filler is itself an AI marker.
2. **Write in the student voice** described below, following the rules in this file.
3. **Self-check against the marker list.** Read `references/markers.md` (the full catalogue with replacements) at least once per task, then go through your draft and replace every marker you find. For files, run the checker script to catch what you missed:
   ```bash
   python3 <skill-dir>/scripts/check_ro_markers.py path/to/file.docx   # also .pptx, .txt, .md
   ```
   It lists each suspicious phrase with its location and a suggested replacement. Treat hits as prompts to rethink a sentence, not as a mechanical find-and-replace – sometimes a word like „de asemenea” is fine once, the problem is repetition.
4. **Deliver** the text/file as the task requires (docx, pptx, chat), plus the one-line note above.

## The student voice

Think of a good 2nd-year UTM student writing the night before the deadline: competent, uses the course terms correctly, but writes like a person, not a press release.

- **Mix sentence lengths.** Some short ones. Then a longer one that explains something with a concrete detail and maybe a subordinate clause. Uniform medium-length sentences are the strongest AI tell.
- **Say things directly.** „Japonia avea puține resurse” – not „Japonia se confrunta cu o disponibilitate limitată a resurselor naturale”. Prefer *este / are / a făcut* over *reprezintă / constituie / dispune de / se remarcă prin*.
- **Be concrete.** Real names, years, numbers, places – ideally Moldovan examples (lei, Chișinău, Bălți, firme locale) when the topic allows. Concreteness is what generic AI text lacks.
- **Allow a personal stance, sparingly.** „Mi se pare că…”, „Din punctul meu de vedere…”, „Sincer, m-a surprins că…”. One or two per text, not in every paragraph.
- **Break the pattern.** Not every paragraph should be claim → explanation → mini-conclusion. Not every list has three items. Some paragraphs can end on a fact, without a moral.
- **Keep transitions plain and varied.** „Apoi”, „Pe de altă parte”, „Totuși”, „De aici”, or simply no connector. Avoid chains of „În plus… Mai mult decât atât… De asemenea…”.
- **No closing clichés.** End sections when the content ends. Only the final *Concluzii* section concludes.
- **Register matches the genre.** A referat is semi-formal (no slang, but no bureaucratic „limbă de lemn” either). A speech/doclad is spoken: shorter sentences, „vă voi povesti”, „uitați-vă la grafic”. Slide text is short phrases, not full sentences.

## Romanian typography and form

- Quotation marks: „…” (opening low, closing high), not "…" or «…».
- Dashes: en dash with spaces ( – ) for asides; avoid long em dashes (—) everywhere – heavy em-dash use is a known AI tell.
- No Oxford comma before „și”.
- Decimals with a comma: 9,2%, 1,5 milioane; thousands with a space or dot (1 500 / 1.500).
- Headings in sentence case: „Rolul statului în economie”, not „Rolul Statului În Economie”.
- Diacritics: keep them correct (ș, ț with comma below, ă, â, î) – teachers expect this in academic work. Don't introduce errors on purpose; that's not what makes text human.
- Formatting: bold only where a real student would bold (a key term on first definition, maybe). No bold in every paragraph, no emoji, no „**Label:** text” bullet lists in prose documents, fewer headings rather than more.

## Quick reference: the worst offenders

Replace these on sight (full list with alternatives in `references/markers.md`):

| Avoid | Write instead (examples) |
|---|---|
| joacă un rol crucial / esențial / vital / cheie | contează mult; a ajutat la; fără X nu ar fi fost posibil Y |
| este important de menționat / merită subliniat că | (delete it – just state the fact) |
| în era digitală / în lumea de azi / în contextul actual | azi; acum; în ultimii ani; (or a concrete year) |
| reprezintă / constituie / servește drept | este; e |
| nu doar…, ci și… (repeated) | și… și…; or two separate sentences |
| subliniind / evidențiind / contribuind la (tacked on at sentence end) | a new sentence with a real subject and verb |
| o tapiserie bogată, peisaj în continuă evoluție, amprentă de neșters | plain description of what actually happened |
| experții afirmă / numeroase studii arată (no source) | name the source, or drop the claim |
| În concluzie / În rezumat / Așadar, putem afirma (inside sections) | (delete; only the final section concludes) |
| În ciuda acestor provocări… / Perspective de viitor (template section) | discuss real problems in place, with specifics |

## Other languages

The user also writes in Russian and English. The same principles apply (varied sentences, concrete detail, no inflated significance, no filler transitions). `references/markers.md` has short Russian and English lists at the end – use them when writing in those languages.
