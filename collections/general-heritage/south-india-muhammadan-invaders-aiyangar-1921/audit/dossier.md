# South India and Her Muhammadan Invaders

- **Author**: S. Krishnaswami Aiyangar (M.A., Professor of Indian History and Archaeology, University of Madras)
- **Imprint**: London, Bombay, Calcutta, Madras: Humphrey Milford, Oxford University Press (printed at the S.P.C.K. Press, Vepery, Madras, 1921)
- **Collection**: `general-heritage`

## Rights & Source Provenance

- **Rights**: S. Krishnaswami Aiyangar (1871–1947). Published 1921: public domain worldwide (US pre-1931; India life + 60; UK/EU life + 70). Edition text and data: CC BY 4.0.
- **Scan**: Internet Archive `southindiahermuh00krisuoft` (University of Toronto copy), 316 leaves rebuilt from continuous-tone JP2 camera scans (`sources/south-india-muhammadan-invaders-aiyangar-1921.originals.pdf`).

## Extraction & Multi-Script Profile

- **Canonical Run**: `g4h-batch-v1` (`gemini-4-hydrogen`, `reader_profile = "transliteration"`), plus Stage 2.5 450-DPI surgical hotspot verification (`hotspots-g38f-v1`, `gemini-3.8-flash`, `33` crops, `$0.1274`).
- **Scripts**: `Latin` (`399,682` chars IAST plus French/orientalist transliterations `Annciçaboury`, `Maç-oud` in Ibn Batuta Appendix B) and `Tamil` (`7,583` chars of Pāṇḍya epigraphic texts in Appendix A, including pillaiyār suḻi `ௐ` on p. 280 and parenthesized vowel sign `முறை(ெ)கட` on p. 262).
- **Section Map (`chapter_map.json`)**: Groups all five epigraphic sub-items under *Appendix A* (`I`, `II`, `III`, `IV(a)`, `IV(b)`) as `kind = "appendix"` ahead of *Appendix B: Ibn Batuta in South India*.

## Diplomatic Ink & Remediation (2026-12-04)

- **Plane-2 Corrections (`corrections/canonical.json`, `2` ops)**: Restored plain `n` across all three occurrences of `Ponparappi`, `Ponparappinār`, and `Ponparappinān` on PDF p. 45 (`p0045-b0003`, verified at 300 & 450 DPI), and restored the crisp printed Tamil numeral + day sign `௭ ௳ ஆன கார்த்திகை` (`U+0BED` + `U+0BF3`) on PDF p. 281 (`p0281-b0015`, verified at 400 DPI and corroborated by the author's p. 283 translation `"on the 7th day of Iraviladhan"`).
- **Attested 1921 Compositor Variants (`scan_checks/2026-12-04-audit.json` & `proof_ledger.json`)**:
  - `12` unaccented spellings (`Pudukotta`, `Devakotta`, `Sivaganga`, `Tiruppattur`, etc.) confirmed verbatim at 450 DPI.
  - Omitted leading footnote numerals on PDF p. 238 (`Tiruppuṭkuḷi Inscription...`) and p. 265 (`தாரரி.`), and raised `1` after `காரண` on p. 282 with no bottom footnote.
  - `1` damaged-ink span (`p. 311` Index `Vēd<unclear>a</unclear>lai`) preserved honestly as `<unclear>`.
