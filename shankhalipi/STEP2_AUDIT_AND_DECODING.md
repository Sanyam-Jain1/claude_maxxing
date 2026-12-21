# Step 2: Do the published readings hold up, and can the real inscriptions be read?

Date: 2026-12-20. All numbers below are produced by the scripts in `src/` from the data in
`data/` (see *Reproduce* at the end). No page images or full texts of copyrighted sources are
stored in this repository: only readings, counts, citations and short quotations.

## Bottom line

1. **No published reading of a shell inscription is supported by evidence beyond its own
   context.** Every reading we could check against an inscription's independent sign count,
   language model or findspot either fails a test or passes only by repeating what the
   neighbouring monument or Brāhmī text already says.
2. **The Mukherjee method cannot produce evidence, by construction.** It discards ornament,
   rotates letters 45–90° and draws on Brāhmī of any period. Under those rules a typical
   ornate sign is compatible with 6–15 different Brāhmī letters. That is enough for an
   attested personal name to "fit" most inscriptions of up to six or seven signs by pure
   chance (Figure 2). Finding a sensible name in an inscription is therefore not evidence
   that the name is written there.
3. **The readings themselves do not look like Gupta-period names.**
   - **Ahmadpur rock shelters (A.K. Singh):** these readings are less name-like than attested
     names, than Prakrit names, and even than names with their letters shuffled at random.
   - **Mukherjee's own readings:** these are more name-like than Singh's. They are still
     reliably worse than attested names, and indistinguishable from shuffled letters (Figure 1).
4. **Two of Mukherjee's readings are the wrong length.**
   - **Barahat trident:** he reads 16 akṣaras on an inscription of 6 signs.
   - **Bharhut 3:** he reads 10 signs where the photograph shows 8–9.
   - **Bharhut 3 also changed between versions:** the numeral went from "20 (or 80)" in 1985
     to "90" in 1990, and the last word changed too.
5. **Decoding the real inscriptions is not possible with the material available.** This
   confirms step 1. There are no machine-readable transcriptions, and the step-1 power
   analysis needs several hundred transcribed inscriptions plus a good model of the names'
   language.
6. **The best bilingual lead is a pillar at Deogarh, and it is identifiable.** It needs a
   new photograph, not more analysis. The Gupta Brāhmī line beside the shell line ends
   *Govindasyedaṃ nāma*, "this is the name of Govinda", and the epigraphist B.Ch. Chhabra
   took *idaṃ nāma*, "this name", to refer to the shell-script line itself. The only
   published photograph (Vats 1952, pl. XIII c) is too coarse to count the signs.
7. **Readers who apply the method to the same inscription do not agree (section 9).** Where a
   second reading was made without leaning on the first reading or on a readable text nearby,
   the two readings share no more consonants than one of them shares with a random attested
   name of the same length (Lala Bhagat: Mukherjee *Bālapyāditya* vs Kumar *vi bhu tā rya tā tā
   dhya*, p = 0.58; Ci-Aruteun and Rajghat pairs, p = 0.61–0.76). High agreement occurs only where
   the second reading depends on the first or on adjacent Brāhmī.

## 1. What was tested

The readings database (`data/readings.tsv`, 97 rows: 89 from the archive.org sweep, 8 added from the 2022 BHU thesis in section 9) holds every published reading I found
in the archive.org sweep (401 items checked; see SOURCES.md):

| Reader | Readings | Source |
|---|---|---|
| B.N. Mukherjee | 10 inscriptions (M01–M10) plus 2 later variants | JAIH 15 (1985); IMB 32–34; quoted in Padigar 2010 |
| A.K. Singh (Mukherjee's method) | 68 (A01–A68), 13 of them corrupted in the printed source and excluded | JBBRAS 71 (1996): 176–177 |
| R. Salomon (explicitly tentative) | 2 (S01, S02) | Sircar Festschrift (1983); JESI 7 (1980) |
| Earlier readers (Kern, Brandes, Jayaswal, Sarkar) | 4, Ci-Aruteun, Java | quoted by Salomon, JAIH 12: 59–61 |
| M.S. Vats | 1, Deogarh | MASI 70 (1952): 28 |
| S.V. Padigar | 1, Rajghat seal | *Gunamadhura* (2010): 209 |
| R. Subrahmanyam | 1 partial | ITIHAS (c. 1980) |

## 2. Are the readings name-like? (`src/audit_readings.py`)

**Method**
- **Model.** A trigram phoneme model (Witten-Bell smoothing) is trained on 889 attested
  early Indian personal names (Fleet 1888, Lüders 1912, *Epigraphia Indica*).
- **Score.** Each reading is scored as bits per phoneme, i.e. how surprising its sound
  sequence is for a name.
- **Reference sets:**
  - **held-out names**, scored by 10-fold cross-validation;
  - **Prakrit names** scored by a model trained only on Sanskrit names (this gives the
    "spelling latitude" allowance a fair hearing);
  - **shuffled names**: names with their letters shuffled at random, with 20 strings per
    reading, length-matched.
- **Length matching.** Long words score lower per phoneme (Spearman ρ = −0.19 among names),
  so each reading is also ranked against names of the same length.

![Figure 1](results/fig_xent.png)

*Figure 1. Each dot is one word. Black bars are medians.*

| Set | Median bits/phoneme | n | Above names' 95th pct. (length-matched) | Binomial p | Mann-Whitney vs names | vs Prakrit | vs shuffled |
|---|---|---|---|---|---|---|---|
| Attested names, held out | 2.69 | 889 | 5% by definition | — | — | — | — |
| Prakrit names, Sanskrit model | 3.11 | 235 | — | — | — | — | — |
| Shuffled names | 3.48 | 1720 | — | — | — | — | — |
| Mukherjee | 3.48 | 22 | 6/22 | 5.8e-4 | 1.2e-4 | 0.11 | 0.96 |
| Singh, Ahmadpur | 3.84 | 65 | 27/65 | 1.7e-18 | 2.8e-17 | 1.0e-6 | 0.0011 (worse) |
| Both (Mukherjee method) | 3.81 | 87 | 33/87 | 8.4e-21 | 2e-19 | 3e-6 | 0.0053 (worse) |

**Two further profile tests (Mukherjee-method readings, pooled)**

| Test | Mukherjee-method readings | Attested names | Comparison |
|---|---|---|---|
| Share of consonants that are aspirates | 11.2% (bootstrap 95% CI 7.9–14.9%) | 5.9% | 99.9th percentile of name samples of the same size: 9.5%; uniformly random letters: 29.7% |
| Jensen-Shannon divergence of the consonant profile from names | 0.101 | — | 99.9th percentile among name samples: 0.021; uniformly random letters: 0.149 |

The consonant profile sits about two thirds of the way from names to random letters.

**Lexical hits are uninformative, not negative.** Only one Mukherjee word (*mahendrāditya*)
occurs in the name lists, and no Singh word does. But even genuine Prakrit names from
Lüders occur in the Fleet and *Epigraphia Indica* lists only 3 times in 195.

**Reading this result fairly**
- **Mukherjee's own readings:** these are a Prakrit-like scatter. They are not
  significantly worse than Prakrit names scored by a Sanskrit model (p = 0.11). The audit
  therefore does not prove them wrong. It shows that they have no more name-structure than
  randomly re-ordered name letters.
- **Singh's Ahmadpur readings, from the same method applied at scale:** these fall
  significantly below even that baseline. Examples: *Gajachachuvoraja*,
  *Vasaujjathayatajatata*, *Chachyurlhaichura*.

## 3. How much freedom does the method allow? (`src/glyph_freedom.py`, `src/chance_names.py`)

**Method**
- **Letter shapes.** The 38 Brāhmī letter shapes of the Noto Sans Brahmi font (33
  consonants and 5 initial vowels) are reduced to skeletons.
- **Variants.** For each letter, "honest" variants are made: rotated up to ±90°, scaled,
  elastically distorted, with strokes thickened. "Ornate" variants add 1–3 random curved
  flourishes.
- **Readers.** A pose-searching chamfer matcher plays two readers:
  - **literal**, which applies Mukherjee's rule that ornament is free: every letter stroke
    must be present, but extra strokes cost nothing;
  - **strict**, which requires every stroke of the sign to belong to the letter.
- **Threshold.** A letter "fits" a sign if its score is within the 95th percentile of the
  true letter's score on honest variants.

| Reader, flourishes per sign | Brāhmī letters that fit one sign | Distinct consonants | True letter fits | True letter is the only fit |
|---|---|---|---|---|
| literal, 0 | 6.5 | 5.4 | 93% | 5% |
| literal, 1 | 8.9 | 7.0 | 96% | 0.4% |
| literal, 2 | 11.5 | 8.8 | 96% | 0.4% |
| literal, 3 | 14.6 | 10.8 | 99% | 0.4% |
| strict, 0 | 1.5 | 1.4 | 96% | 64% |
| strict, 1 | 0.1 | 0.1 | 7% | 4% |

**Interpretation**
- **The dilemma.** A strict reader can read plain Brāhmī but fails as soon as there is any
  ornament. A reader who discounts ornament, as anyone reading the shell script must, can
  find many letters in every sign. This is the quantitative form of A.K. Singh's own remark
  that the style "defies any attempt to make a standard chart of letters".
- **The consequence.** Mukherjee's rules ("no organic link" ornament discarded, rotation
  45–90°, any regional or period form) do not choose between letters. The choice is made by
  the reader's expectation of what the text should say.

**Chance matches.** Next I asked how many real names would "fit" an inscription by chance:

1. For n = 3–7 signs, draw ornate sign sets with the literal reader's per-sign fit sets.
2. Ask how often a given attested name of n akṣaras is compatible with them. Vowel signs are
   free, because Mukherjee treats vowel marks as part of the flourish.

![Figure 2](results/fig_chance.png)

*Figure 2. Expected number of attested names out of 1,000 that fit a random ornate
inscription by chance. Log scale. Above the black line, finding a fitting name is
expected even when the inscription says something else entirely.*

| Signs | 0 flourishes | 1 | 2 | 3 | strict |
|---|---|---|---|---|---|
| 3 | 15 | 38 | 72 | 122 | 0.17 |
| 4 | 3.5 | 10 | 27 | 54 | 0.01 |
| 5 | 0.6 | 2.8 | 10 | 27 | <0.001 |
| 6 | 0.1 | 1.0 | 6.4 | 25 | <0.001 |
| 7 | 0.15 | 1.0 | 2.8 | 14 | <0.001 |

**These are lower bounds.** The test uses one Aśokan-style font, not the full range of
Kuṣāṇa and Gupta regional forms Mukherjee allows. It does not allow Prakrit spellings or
abbreviations, and it counts only single names. Mukherjee's readings also include phrases
and descriptions ("a goat with auspicious marks"), which enlarge the space enormously. The
literal reader's space of possible readings for a 6-sign inscription with 2 flourishes per
sign is about 10^10.7 akṣara strings.

## 4. Do the readings fit the inscriptions they claim to read? (`src/length_test.py`)

**The rule.** An abugida sign is one akṣara (consonant cluster plus vowel). A final anusvāra
or visarga is counted both as a mark on the previous sign and as a separate sign, and a
numeral counts as one sign. Sign counts are independent of the reader
(`data/sign_counts.tsv`).

| Inscription | Signs (source) | Reading | Akṣaras | Verdict |
|---|---|---|---|---|
| Barahat trident | 6 (Salomon) | Mukherjee: *anila-chamchala-sahaya-Mrig(anka)-Lalatat* | 16 | **fail** |
| Bharhut 3 | 8–9 (our count from the 2023 photograph; Salomon cites an 8th character) | Mukherjee: *Savacare 20 (or 80) phuva vucavo* | 10 | **fail** (moderate confidence) |
| Khairigarh horse | 6 (Salomon) | Mukherjee: *Śrī Mahendrāditya* | 6 | pass |
| Ci-Aruteun | 7–8 (Salomon; Padigar) | Kern: *Pūrṇṇawarmma padam* | 6–7 | pass |
| Ci-Aruteun | | Jayaswal: *Śrīpūrṇṇavarmaṇaḥ* | 6–7 | pass |
| Ci-Aruteun | | Sarkar: *Śrī Cirutrudeśa śrī* | 7 | pass |
| Rajghat seal | 6–7 (Salomon, from the seal) | Salomon: *Sucitrarasabhājī* | 7 | pass |
| Rajghat seal | | Padigar: *Avimukteśvaraḥ* | 6–7 | pass on length; **fails** Salomon's per-sign test (below) |
| Deogarh pillar | 6–9 (our rough estimate; poor photograph) | Vats: *Śrī Govinda*; Mukherjee: *Śrī Govindasya* | 4; 5 | not scored |

**Further checks on these readings**
- **Bharhut 3, sign identity.** Salomon (JAIH 12 Suppl.: 46–47, 57) identifies three of its
  signs: characters 2 and 8 are the same graph (a semicircle with a loop below), character 6
  is a bare circle, and character 7 is the "drop and loop". I aligned Mukherjee's akṣaras
  with the signs one-to-one from the start, counting the numeral as one sign: *sa va ca re
  [20] phu va vu …*. This gives:
  - **Signs 2 and 8:** the same graph, read *va* and *vu*. Same consonant, different vowel,
    so this is consistent.
  - **Signs 2 and 7:** two different graphs, both read *va*. This is not consistent with an
    abugida.
  - **The 1990 version** puts *va* and *phu* on signs 2 and 8, which breaks even the first
    check.

  Mukherjee's reading has more akṣaras than the inscription has signs, so some alignment
  other than one-to-one must be meant. He does not say which, so this check is suggestive
  only.
- **Khairigarh horse.** The reading passes on length. But the Brāhmī label on the same horse
  names *—dda Guttassa*, which is (Samu)dragupta, while the shell reading gives the title of
  Kumāragupta I. It matches the modern attribution of the horse to Kumāragupta's horse
  sacrifice, not the label on the object.
- **Rajghat seal.** Salomon examined the seal itself (JESI 9: 26–28). He tested the obvious
  alignments with the Brāhmī on the reverse, *avimukteśvara-bhaṭṭārakaḥ* (10 akṣaras):
  - **Six-sign alignment** (*a-vi-mu-kte-śva-ra*): sign 1 has a subscript, which *a* cannot
    have. Sign 4 is bare, so it cannot be *kte*. Sign 5 has a superscript suggesting ā and
    no subscript, so it cannot be *śva*.
  - **Seven-sign alignment** (*avimukteśvarasya*): fails the same way.

  Padigar's later *Avimukteśvaraḥ* repeats the rejected alignment. Salomon's own
  *Sucitrarasabhājī* was made from a photograph before he knew of the Brāhmī. He called it
  tentative, and it remains untested.
- **Pass verdicts are weak evidence.** Five of the six passes are readings that repeat the
  adjacent Brāhmī, the place, or the object's known attribution, where the reader could choose
  a text of the right length.

## 5. Context echo (`data/context_echo.tsv`)

**What I checked.** For each reading, I asked whether it says something already visible or
known at the findspot.

| Reader | Readings checked | Repeat the context | Partial | Do not |
|---|---|---|---|---|
| Mukherjee | 10 | 6 (horse ×2, Deogarh, Lala Bhagat, Bharhut, Barahat) | 1 (Susunia) | 3 (Lauriya Araraj, Mathura, Rajaona) |
| Kern, Brandes, Jayaswal, Sarkar (Java) | 4 | 4 | 0 | 0 |
| Vats (Deogarh), Padigar (Rajghat) | 2 | 2 | 0 | 0 |
| Salomon (Rajghat) | 1 | 0 | 0 | 1 (made without knowledge of the reverse) |

For the three Mukherjee readings marked "do not", I have no adjacent readable text to compare;
"no echo" here means only that none was found.

**Why it matters**
- **Salomon's comparison.** He compared every shell inscription that has a readable Brāhmī
  text beside it. In no case do the two match in length and internal repetition (JAIH
  11–12; Salomon & Revire 2023: 361).
- **What context echo means.** Context echo means a reading was chosen from the
  surroundings. Combined with section 3 (any name can be made to fit), it means the
  readings carry no independent information about the script.
- **The earliest instance is 1952.** Vats printed "In shell characters: Sri Govinda"
  directly above Chhabra's reading of the Brāhmī line. Padigar (2010: 208) says this
  reading was inferred from the Brāhmī, and Mukherjee's *Śrī Govindasya* (1985) followed it.

## 6. Decoding the original: what can and cannot be done

**What cannot be done now.** A statistical decipherment of the real corpus is not possible
from open material:
- **No transcriptions.** No transcribed sign corpus exists in machine-readable form.
  Salomon's sign inventory (StII 11/12, 1986) and his statistics (Adyar Library Bulletin 46,
  1982) are not openly available.
- **Too few usable photographs.** The open photographs (JAIH 12 figs. 1–20; Festschrift
  pls. 1–7; Salomon & Revire 2023) cover perhaps 40 inscriptions, at halftone resolution.
- **Step 1's bar is far higher.** It needs several hundred transcribed inscriptions plus a
  good model of the names' language before a substitution decipherment gets most signs right.
- **Shortcuts would be another unsupported claim.** Transcribing 40 halftones by eye and
  running the step-1 decoder on them would produce exactly what this report argues against.

**What can be done is to find and specify the constraints a true decipherment must meet.**
The material contains two near-bilinguals and several constraint sets.

1. **Deogarh pillar: the best bilingual lead.**
   - **Location.** Daśāvatāra temple, left porch pillar, south face. Vats 1952: 28, pl. XIII c.
     This is Salomon's Deogarh no. 3, which he did not see ("not now open to public view",
     JAIH 11: 27).
   - **The Brāhmī line.** In Chhabra's reading: *[śrīmataḥ Ke]śa[ra]pura-svāmi-pādīya-
     bhāgavata- / Govindasyedaṃ nāma*, "This is the name of the illustrious Bhāgavata
     Govinda, votary of the Lord of Keśarapura".
   - **Why it is the strongest constraint.** Chhabra notes that *idaṃ nāma*, "this name",
     refers to the shell line beside it. No other known pair has an explicit statement that
     the shell text is the name. If he is right, the shell line spells a form of Govinda's
     name.
   - **Candidate texts:**

     | Candidate | Akṣaras | Repeated sign positions |
     |---|---|---|
     | *śrī-go-vi-nda* | 4 | none |
     | *go-vi-nda-sya* | 4 | none |
     | *śrī-go-vi-nda-sya* | 5 | none |
     | *bhā-ga-va-ta-go-vi-nda* | 7 | none |
     | *go-vi-nda-sye-daṃ-nā-ma* | 7 | none |
     | *śrī-bhā-ga-va-ta-go-vi-nda* | 8 | none |

   - **What the plate shows.** Vats's photograph (100 dpi in the only scan) shows roughly six
     to nine sign-like units under one long arching stroke. That is more than *Śrī Govinda*
     needs, but the boundaries cannot be fixed.
   - **What would settle it.** A raking-light photograph or RTI of the pillar would settle the
     sign count and show whether any sign repeats. That would rule out or keep each candidate.
   - **Why it matters beyond Deogarh.** If a candidate survives, its signs become anchors that
     can be searched for across the corpus. The *go* or *nda* sign, for example, should then
     recur in other names. That is a testable prediction, which no reading so far has offered.
2. **Rajghat seal.** It probably does not read as the Brāhmī on its reverse (Salomon's
   per-sign evidence, above). It still gives one firm structural fact: its signs have
   separable subscript and superscript marks, as an abugida would.
3. **Positional regularities (Salomon, JAIH 12: 56–59):**
   - some signs occur only initially, which suggests initial vowels;
   - a circle with a diagonal stroke recurs finally, which suggests a case ending or a
     common final name element;
   - the "drop and loop" is the commonest sign.

   Once Salomon's counts are available, the step-1 name corpora give a test. In the
   three attested name lists, 13–14% of names begin with a vowel. If shell inscriptions are
   names, the initial-only signs together should open roughly that share of inscriptions (a
   little more if *śrī* or a title is often prefixed, which would itself show up as one very
   common initial sign). A share far from this would count against the names hypothesis. The
   lists give name stems, so they say nothing about case endings; the commonest stem-final
   akṣaras are *-ta*, *-ka* (Prakrit list), *-tta* (as in -datta, -gupta) and *-n* (as in
   -varman).
4. **Duplicates.** All ten Mansar inscriptions repeat one text. Ajanta Cave 9 repeats one
   on two pillars, and Kheri 5, 8 and 30 repeat. Kheri 23 matches a Muṇḍeśvarī text
   (Salomon 1983). These give within-text sign-variation data, which shows how much one sign
   varies between writers. That is exactly what the glyph test in section 3 has to assume.

5. **Known internal repetition patterns.** Any reading of these inscriptions must reproduce
   them. They are free of any assumption about sign values:

   | Inscription | Signs | Repetition | Source |
   |---|---|---|---|
   | Bharhut 3 | 8–9 | sign 2 = sign 8 | Salomon, JAIH 12 Suppl.: 46–47 |
   | Si Thep (Thailand) | 7 | sign 5 = sign 2; sign 6 = sign 3 without its subscript | Salomon & Revire 2023: 365–366 |
   | Kheri 23 and Muṇḍeśvarī site C | 6 and 5 | first four signs identical (a name and its variant?); fifth differs | Salomon 1983: 77 |
   | Mansar 1–10; Ajanta Cave 9 (two pillars); Kheri 5, 8, 30 | — | whole text repeated | Salomon, JAIH 11 |

   A repeated sign inside one short name is informative. Only 12% of the 889 attested names
   repeat a consonant at all, most often *n*, *k*, *v*, *d*, *r* and *s*. So a pattern like
   Si Thep's rules out most candidate names, which a length match alone does not.

## 7. A test any future reading should pass

Based on the above, I propose these minimum conditions before a shell reading is treated as
evidence:

1. **Independent sign count.** The reading's akṣara count matches a sign count made by
   someone else, or before the reading.
2. **Sign identity.** The same sign gets the same value everywhere: within the inscription,
   across duplicates, and across every other inscription the reader has read. A published
   sign table makes this checkable.
3. **No context echo,** or the reading predicts something the context does not show.
4. **Beats chance.** The reader's rules are written down precisely enough to estimate, as in
   Figure 2, how many names would fit by chance. The reading must be much less likely than
   that.
5. **Out-of-sample prediction.** Values fixed from some inscriptions produce plausible names
   from inscriptions that were not used to fix them.

None of the published readings meets conditions 2, 4 or 5, because the readers do not
publish sign tables or rules precise enough to test.

## 8. How this could be wrong

- **The name model is only a proxy for Gupta-period names.** It is built from Fleet,
  Lüders and *Epigraphia Indica* lists (Sanskrit and Prakrit, 3rd c. BCE – 8th c. CE). The
  Prakrit-under-Sanskrit control (3.11 bits) shows how much spelling variation costs. It
  explains Mukherjee's scores but not Singh's.
- **The glyph test uses one modern font and synthetic flourishes,** not real shell signs. It
  measures the latitude the method's rules allow. It does not measure the true ambiguity of
  real signs. With real Gupta letterforms and real ornament the numbers will change.
  Because Mukherjee also allows period and regional variation, they are more likely to go up.
- **The Bharhut and Deogarh counts are our own, from published photographs.** Bharhut is
  moderate confidence and Deogarh low. Only the Barahat failure rests on Salomon's count
  alone. To see how reliable such counts are, I counted signs blind on every plate in the
  JAIH 12 scan before looking up Salomon's counts (`data/photo_catalogue.tsv`):
  - **Explicit counts:** in two of the three cases where Salomon states a count, my range
    contained it (Son-bhandar, Salihundam 14).
  - **The miss:** for Kheri 23 I counted 7–9, and 7–8 on a sharper photograph, where
    Salomon gives 6. I had counted detached ornament as signs.
  - **Lower bounds:** all four of Salomon's lower bounds (references to the *n*-th
    character) were consistent with my ranges.

  My counts therefore lean high, if anything. For Bharhut 3 that makes Mukherjee's ten
  signs even less likely. For Deogarh it means the true count may be nearer five, which
  would bring *Śrī Govindasya* (5) back into range. That is one more reason the Deogarh
  pillar needs a proper photograph.
- **Some readings are known only through quotation.** Padigar's list (M08–M10) and the
  Singh readings had typesetting problems in the source. Those visibly corrupted were
  excluded. The Singh result still holds when every reading with an unusual letter sequence
  is dropped (22/58 above the 95th percentile, p = 2.3e-14).
- **Two key Mukherjee sources were not found:** *Decipherment of the Shell Script* (1983)
  and Sharma (ed.) 1990. They may contain a sign table, which would enable condition 2 above.

## 9. New material: the 2022 BHU thesis (added 2026-12-21)

Source: Devendra Kumar, *Prācīn Bhārat meṁ Śaṅkha Lipi* (PhD thesis, Banaras Hindu University,
2022; Shodhganga hdl 10603/457533), supplied as PDFs. The thesis text is in the legacy Kruti Dev
font encoding; we converted it to Unicode with a mapping script (scratch tool, not stored) and
read it in full. It contains a catalogue of 105 inscriptions (63 of them from Muṇḍeśvarī),
109 plate images and a chapter on decipherment attempts. Nothing from the thesis is stored here
except readings, counts, page references and our judgement of each plate.

### 9.1 New readings

| id | reader | inscription | reading | thesis page |
|---|---|---|---|---|
| K01 | D. Kumar | Tigwan 1 (Salomon: 7 signs) | *Ca vṛtte bhavanam* | 132–133 |
| K02 | D. Kumar | Lala Bhagat pillar (= M04) | *vi bhu tā rya tā tā dhya* | 133–134 |
| K03 | D. Kumar | Muṇḍeśvarī, pl. III.6 | *citaṇa bhiti* | 135 |
| K04 | D. Kumar | Muṇḍeśvarī, pl. III.23 | *yaśoyaghatha* | 135 |
| K05 | D. Kumar | Muṇḍeśvarī, pl. III.24 | *cetyantyo yant bhūta* (garbled in print) | 135 |
| K06 | D. Kumar | Muṇḍeśvarī, pl. III.40 | *satyosatya* | 135 |
| SG1 | A.K. Singh, quoted by Kumar | Muṇḍeśvarī, pl. III.23 (= K04) | *yiśaurtharyaighatha* | 135 |
| P01 | S.K. Pandey, quoted by Kumar | Bhāpel (7 signs) | *Śrīmān Ravicandra* | 50 n. 109 |

Kumar's method is the Mukherjee method: he compares the basic shapes with Gupta and Kuṭila
Brāhmī and says the signs "derive from Brāhmī with Kuṣāṇa, Gupta and ornamental Kuṭila
influence". He does not publish a sign table. His chapter 5 lists the consonants he has
identified (ga, gha, ca, ṇa, ta, tha, dha, na, bha, ma, ya, ra, la, va, śa, sa) and says that no
independent vowel could be read.

**Length.** K01 (7 akṣaras, Tigwan 1 has 7 signs) and P01 (7 on a 7-sign eye-copy) pass the
length test. Lala Bhagat is not scored: on the only image (an estampage, pl. I.14) I count 5
clear units and one or two possible ones, so both Mukherjee's 5 and Kumar's 7 fit.

**Name-likeness.** Kumar's eight reading words score like the other method readings: median
3.90 bits/phoneme, 4 of 8 above the 95th percentile of length-matched names (binomial
p = 0.0004). This is a weak test here, because K01 is a phrase rather than a name.

### 9.2 Do two readers of one inscription agree? (`src/reader_agreement.py`)

If the method recovers what is carved, two people applying it to the same signs should
largely agree. We compare each pair of readings of one inscription by the longest common
subsequence of their consonant classes: the first consonant of each akṣara, with aspirates
merged and vowels ignored. This is a generous measure. Chance is estimated by replacing one
reading with a random attested name of the same length.

| inscription | readings | akṣaras | shared consonants | p (chance) | dependence |
|---|---|---|---|---|---|
| Lala Bhagat | Mukherjee *Bālapyāditya* / Kumar *vi bhu tā rya tā tā dhya* | 5 / 7 | 2 | 0.58 | none known |
| Ci-Aruteun | Kern / Sarkar | 6 / 7 | 2 | 0.62 | Kern from the Brāhmī verse |
| Ci-Aruteun | Jayaswal / Sarkar | 6 / 7 | 2 | 0.76 | Jayaswal from the Brāhmī verse |
| Rajghat seal | Salomon / Padigar | 7 / 6 | 2 | 0.61 | Padigar from the Brāhmī reverse |
| Ci-Aruteun | Kern / Jayaswal | 6 / 6 | 4 | 0.05 | both from the same Brāhmī verse |
| Deogarh | Mukherjee / Vats | 5 / 4 | 4 | <0.001 | both from the adjacent Brāhmī |
| Muṇḍeśvarī III.23 | Singh / Kumar | 6 / 5 | 4 | <0.001 | Kumar revises Singh |
| Bharhut 3 | Mukherjee 1985 / 1990 | 10 / 10 | 9 | <0.001 | same reader |

The pattern is clean, though the numbers are small:
- Every pair with real agreement has an obvious shared source: the same Brāhmī text, an
  earlier reading being corrected, or the same author.
- Every pair without such a source agrees at chance level.

This is condition 2 of section 7 failing between readers, not just within one reader's work.

**Caveats.**
- These are four independent comparisons, three of them at one site (Ci-Aruteun).
- Kumar may have known Mukherjee's Lala Bhagat reading. Mukherjee's note on the pillar is in his
  bibliography, though he never quotes the reading. If he knew it and still disagreed, that
  makes the point more strongly.

### 9.3 What the derivation drawing shows

Plate I.5.2 reproduces a three-row derivation of the Khairigarh horse inscription in the form
of Mukherjee's reading. Its rows are:
1. the inscription;
2. six extracted signs;
3. six Brāhmī-like forms.

Kumar does not name the source. In the drawing:
- Signs 4, 5 and 6 are each shown re-oriented, marked with "=" and a dotted box, before they
  match a Brāhmī form.
- Sign 1 is given two alternative Brāhmī forms.
- The large spirals and the long tails of the inscription are dropped.

These are the degrees of freedom that our glyph test modelled (section 3): rotation, choice
between letter variants, and discarding ornament. Here they are taken from a worked example
of the method rather than from our reading of its description.

### 9.4 The plates: how much new transcribable material?

We graded all 109 plate images (`data/photo_catalogue.tsv`, rows "Kumar 2022 pl. …"):

| | plates | grade A (signs separable) | grade B (partly) | grade C (not usable) |
|---|---|---|---|---|
| all | 109 | 17 | 55 | 37 |
| Muṇḍeśvarī (III.4–66) | 63 | 5 | 35 | 23 |

The images are about 700 px wide, printed halftone and then scanned. Most of the Muṇḍeśvarī
plates are new field photographs of weathered blocks. The thesis treats all 63 as shell
inscriptions, but by our judgement:
- 20 are shell inscriptions of grade A or B;
- 12 are ordinary box-headed script;
- 7 are ornamented letters that are partly readable as ordinary script;
- 6 are site views or mixed surfaces;
- the rest are too faint to use.

Kumar's three Muṇḍeśvarī readings that are illustrated (K04, K05, K06) are all of
inscriptions in this "ornate" class. They are not typical shell inscriptions.

So the thesis does **not** supply the corpus a decipherment needs: step 1 put that at several
hundred transcribed inscriptions. It adds roughly 20 to 25 usable new photographs of shell
inscriptions, most of them at Muṇḍeśvarī, and sharper copies of a few known ones.

We made no blind sign counts on these plates. For most inscriptions with a published count, we
had already read that count before seeing the plate.

The material is useful in two ways:
- **Muṇḍeśvarī.** It gives a single-site cluster for a future photographic campaign at
  Muṇḍeśvarī, where repeated names between nearby pilgrims' records could be tested
  (cf. Kheri 23 / Muṇḍeśvarī C, section 6).
- **Tigwan 1.** It gives a clean, published 7-sign inscription with an explicit sign-by-sign
  reading (K01). Salomon's sign classes check that reading:
  - Salomon (JAIH 12: 56–58) assigns sign 5 to his "shell" class and sign 4 to his "double
    curl" class.
  - Kumar reads them *va* and *bha*.
  - Any other occurrence of those classes that Kumar reads differently is a contradiction.
  - He has published no other reading of those classes, so the test cannot yet be run.

## Reproduce

```
cd src
python3 audit_readings.py --data ../data --out ../results/audit_readings.json
python3 glyph_freedom.py --font <NotoSansBrahmi-Regular.ttf> --out ../results/glyph_freedom.json --n-cal 10 --n-orn 6
python3 chance_names.py --glyph ../results/glyph_freedom.json --data ../data --out ../results/chance_names.json --trials 3000
python3 length_test.py --data ../data --out ../results/length_test.json
python3 reader_agreement.py --data ../data --out ../results/reader_agreement.json
python3 plot_audit.py --results ../results
```

The font is the OFL-licensed Noto Sans Brahmi from Google Fonts. It is not stored here.
