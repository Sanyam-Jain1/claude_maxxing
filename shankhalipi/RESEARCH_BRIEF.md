# Śaṅkhalipi (shell script): research brief and proposed plan

Status (2026-12-20):
- **Phase 0 done**: see [STEP1_POWER_ANALYSIS.md](STEP1_POWER_ANALYSIS.md). The result: the
  corpus is large enough; the bottleneck is how well the language of the names is known.
- **Source access**: see [SOURCES.md](SOURCES.md). Salomon's 1977–79 report (with plates),
  his 1980/1982 Rajghat notes and 1983 Muṇḍeśvarī paper, and Mukherjee's own 1985 statement
  of his method are openly available. Salomon 1982a/1986, Mukherjee 1983 and Sharma 1990 still
  need a library.
- **Phase 1 (audit) done, with a decoding assessment**: see
  [STEP2_AUDIT_AND_DECODING.md](STEP2_AUDIT_AND_DECODING.md). No published reading survives as
  independent evidence; the Mukherjee method's rules let attested names fit most inscriptions
  by chance; two Mukherjee readings fail an independent sign count. The best bilingual lead is
  the Deogarh pillar (Vats 1952 pl. XIII c), which needs new photography.
- **2022 BHU thesis processed** (STEP2 §9): 8 more readings; readers applying the method to
  the same inscription agree only at chance level unless they share a source; about 20–25 new
  usable shell photographs (mostly Muṇḍeśvarī), not the hundreds a decipherment needs. The
  sign inventory (Salomon 1982a, 1986) is in UW Special Collections, Salomon papers, Box 4.
- **Image sweep** (SOURCES.md, 'Image sweep'): 875 images gathered locally, not filtered for quality and not in git, and listed in `data/image_manifest.tsv`. Plates new to this project: Muṇḍeśvarī shell slabs (Sircar Festschrift 1983, pls. 4–7), Khandagiri and Eran 5/6 (Asher & Gai 1985, pls. 7–8), the Rajghat seal plate, a painted inscription at Bhimbetka, Prinsep's Barahat eye-copy (1836), and Commons field photos (Silhara, Pasir Awi, Muara Cianten, Ci-Aruteun, Rajgir, Eran, a Deogarh pillar).

(The plan below was written before Phase 0; it is kept as written.)

## 1. What is actually known

The most recent authoritative statement is Salomon & Revire 2023 (open access, CC BY-NC).
Everything below comes from that article unless another source is named.

- **Corpus size.** About 640 inscriptions from 67 Indian sites were documented by Salomon
  (1977–86). Sharma 1990 (ch. 6) adds more than 100 from Madhya Pradesh: 92 at Ahmedpur, 31 at
  Gupha-Maser, and many painted examples near Bhopal. The estimated total is "at least some
  800" in India. There are 4 in Indonesia (3 in West Java, including Ciaruteun beside
  Pūrṇavarman's Sanskrit inscription and Muara Cianten; 1 in West Kalimantan), and 1 at
  Si Thep in Thailand. Up to 125 are at Muṇḍeśvarī alone.
- **Text length.** Inscriptions are "nearly always between four and eight characters".
- **Date.** At least the 4th–7th century CE, from co-occurrence with dated Brāhmī. Pathari
  shows the script survived into the 9th century.
- **Presumed content.** Personal names of pilgrims. The evidence is their brevity, their
  location at religious sites, and the pilgrims' records in other scripts found alongside them.
- **Presumed structure.** An abugida. The central conch-shaped characters would be consonants,
  and the flourishes would be exaggerated vowel signs or subscript consonants.
- **Sign inventory.** A statistical projection gave about 47 graphs, close to Brāhmī's ideal
  46 for Sanskrit (Salomon 1982a: 100–103). A provisional graph inventory is in Salomon 1986:
  149–152. The central characters are "assimilated to a conch-like form … very difficult to
  distinguish and catalog."
- **Brāhmī–shell pairs.** Several shell inscriptions sit right beside short Brāhmī name
  inscriptions. When the pairs were compared they did not match: different syllable counts and
  different repetition patterns (Salomon 1982a: 134–141; 1982b on the Rajghat seal). **No
  bilingual text is known.**
- **Orientation.** Shell inscriptions written vertically on pillars read top-down
  (Salomon 1980: 45; 1986: 110).
- **Copied model.** Eran 1 was carved from a model whose full form can be reconstructed
  (Salomon 1982a: 132–133). This is evidence for a scribal tradition with stable letterforms.
- **Status.** "The shell script must still be considered completely undeciphered, some claims
  to the contrary notwithstanding." The authors raise the possibility that it is
  *undecipherable*, because the artistic function swamped the communicative one (an analogy
  to graffiti "tags").

### The Mukherjee claim

- Mukherjee 1981 (*Indian Museum Bulletin* 16: 128–137); 1983 (*Saṃgrahālaya-purātattva
  Patrikā* 31: 1–46); 1990 (in Sharma 1990: 45–71). He treats the signs as ornamental
  Brāhmī, often rotated.
- Rebuttals: Salomon 1982a: 142–146 and Salomon 1987 (*JAOS* 107/2: 313–315,
  doi:10.2307/602840). One criticism is that Mukherjee read an inscription upside down.
- Salomon & Revire's example: Mukherjee read Bharhut 3 as *Savachare 90 phuva phuchavo* =
  *saṃvatsare 90 pūrva utsavaḥ*, "in the year 90, the Eastern festival" (Mukherjee 1990: 26).
  This conflicts with the observation that no shell inscription contains dates or numerals.
- Support for Mukherjee is anecdotal. The Wikipedia talk page has one editor calling it
  "completely convincing", with no page citations. No peer-reviewed defence was found.

### What has *not* been done (as far as I could find)

- No public digital corpus, transcription standard, or machine-readable sign list.
- No quantitative test of Mukherjee's readings. Salomon's rebuttal is qualitative.
- No modern computational analysis: no shape clustering, no positional/distributional
  modelling, no decipherability power analysis.
- Caveat: one search summary mentioned a GitHub project "DanieleCorso/sankhalipi" with about
  37 Commons photos and 22 catalogued inscriptions. The URL returned 404, so this is
  **unverified**. It needs checking before any claim of priority.
- Correction to the starting premise: the problem *has* been examined systematically, by
  Salomon (1977–86), including statistics. The gap is in computational method and open data,
  not in systematic study.

## 2. Available material

| Material | Where | Access |
|---|---|---|
| Hand copies and photos of about 640 inscriptions | Salomon 1977–78, 1978–79 (= 1980 book), 1982a, 1986 | Print journals. Not found online. Needs a library or ILL |
| About 100+ more, plus Mukherjee readings | Sharma (ed.) 1990, *Studies in the Shell Script*, Agam Kala Prakashan | Indian print book. Hard to obtain |
| Mukherjee's sign values | Mukherjee 1981, 1983, 1990 | Indian museum bulletins. Hard to obtain |
| Recent survey and figures | Salomon & Revire 2023, doi:10.1556/062.2023.00338 | Open access |
| Photos | Wikimedia Commons (few: a quick search found about 3), Zenodo ERC archive (Willis, Udayagiri), British Library (Cousens, Eran: images unavailable) | Scattered. Licences vary |
| Comparative Sanskrit name data | DHARMA project EpiDoc repos (github.com/erc-dharma), Siddham | Open. Name tagging not yet verified |
| Salomon's papers | University of Washington Special Collections ("Richard G. Salomon papers") | Archive. May hold field notes |

## 3. Proposed plan, in order of increasing risk

### Phase 0: Decipherability power analysis (no shell data needed; ~1–2 weeks)
Build a realistic simulator. Take real Gupta-era Sanskrit and Prakrit personal names (4–8
akṣaras) and encode them with a hidden sign mapping. Add realistic damage: sign mergers (a
true inventory of about 47 to 60 signs collapsed by conch-assimilation), transcription noise,
unknown vowel diacritics, and corpus sizes from 100 to 800. Then run the strongest available
methods on it: frequency/positional matching, HMM/EM substitution decipherment,
combinatorial-optimisation decoders. Measure how much of the mapping can be recovered.

**Why first:** it answers "is decipherment possible in principle with this corpus?" before
months of transcription. It is also the null model for Phase 1.

### Phase 1: Quantitative audit of Mukherjee's decipherment (needs his papers)
1. **Internal consistency.** Encode his sign→value assignments as a table. Measure how often
   one graph gets several values and how often different graphs get the same value. Do this
   across inscriptions, across duplicates, and under his rotation allowances.
2. **Degrees-of-freedom null test.** Generate random sign→value mappings with the same
   freedoms he used (rotation, Sanskrit/Prakrit spelling latitude, abbreviations, numerals).
   Score the "readings" these produce against a Gupta-era onomastic and lexical model. If
   random mappings produce readings as "plausible" as his, the decipherment carries no
   evidential weight.
3. **External constraints.** Check whether his readings respect things known independently:
   no numerals or dates attested, top-down orientation, the Eran 1 model reconstruction.

**Outcome either way is publishable:** a quantitative refutation, or the first statistical
support for his readings. Venues: *JAOS*/*IIJ* note, ACL ML4AL workshop, *Digital Scholarship
in the Humanities*.

### Phase 2: Open corpus and sign list (needs Salomon's and Sharma's drawings; months)
- A transcription scheme with explicit uncertainty: graph ID, alternative IDs, flourish
  classes, orientation, damage. Two independent coders, with agreement reported.
- Release as CC-BY data plus a sign catalogue with images, where licences allow.
- Analyses: an inventory estimate with confidence intervals (updating Salomon's 47);
  positional statistics; a test of the "names" hypothesis against Gupta name structure (length
  distribution, a recurring initial sign that could be *śrī*, recurring finals that could be
  name-elements like -gupta, -deva, -datta, -mitra, -sena, -varman, -bhaṭa).

### Phase 3: Partial decipherment attempt (low probability)
Only if Phase 0 says recovery is possible at the corpus size and noise level Phase 2 actually
achieves. Pre-register the method and the success criteria before looking at results.

## 4. Main risks and failure modes

1. **Data access is the critical path.** The source drawings are in print-only Indian and
   American journals and one hard-to-find Indian book. This session cannot get them. Without
   them, Phases 1–3 cannot start.
2. **Sign identification is the actual unsolved problem.** Every transcription carries the
   transcriber's guesses about what a sign is, and computation cannot remove that
   subjectivity. Inter-coder agreement only measures it.
3. **Very little information.** About 800 × ~6 signs, no bilingual text, proper names (the
   most arbitrary vocabulary there is), and an unknown mix of Sanskrit and Prakrit. Phase 0 may
   well show the script is undecipherable from this corpus alone. That is a legitimate
   result, but not the one hoped for.
4. **The script may encode less than we assume.** It may not be strictly one sign per sound
   (Salomon's "tag" hypothesis).
5. **Expertise.** Sanskrit epigraphy and palaeography are needed to judge readings. Contact
   Salomon, the DHARMA team (Revire, Griffiths, Francis) or Willis early.
6. **Priority.** Verify there is no recent computational work, including the unverified GitHub
   project and the Indian-language literature, before claiming novelty.

## 5. Key references

- Salomon, R. 1977–78, 1978–79. "Preliminary Report on the Shell Inscriptions" I–II. *JAIH* 11–12, Suppl.
- Salomon, R. 1980. *Shell Inscriptions*. Calcutta: CAS in AIHC.
- Salomon, R. 1982a. "Progress toward Decipherment of the Shell Inscriptions." *Adyar Library Bulletin (Brahmavidyā)* 46: 93–172.
- Salomon, R. 1982b. "More on the Rajghat Shell Character Seal." *JESI* 9: 26–28.
- Salomon, R. 1986. "New Śaṅkhalipi (Shell Character) Inscriptions." *StII* 11/12: 109–158.
- Salomon, R. 1987. "A Recent Claim to Decipherment of the 'Shell Script'." *JAOS* 107/2: 313–315.
- Salomon, R. 1998. *Indian Epigraphy*. OUP.
- Salomon, R. & N. Revire 2023. "A Unique Śaṅkhalipi (Shell-script) Inscription from Si Thep, Thailand." *Acta Orientalia Hung.* 76/3: 355–371. doi:10.1556/062.2023.00338
- Mukherjee, B.N. 1981, 1983, 1990, 2005 (see §1).
- Sharma, R.K. (ed.) 1990. *Studies in the Shell Script*. Delhi: Agam Kala Prakashan.
- Neuss, J. 2003. "The Temple of Muṇḍeśvarī." *Berliner Indologische Studien* 15–17: 531–585.
- Methods: Corazza et al. 2022 (Cypro-Minoan sign clustering); the *Computational Linguistics* 50(2) 2024 survey of computational decipherment of Aegean scripts; Knight & Yamada 1999 / Knight et al. 2006 (EM decipherment).
