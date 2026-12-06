# The Beginnings of South Indian History

- **Author**: S. Krishnaswami Aiyangar (Professor of Indian History and Archaeology, University of Madras)
- **Series**: Madras University Special Lectures on Indian History and Archaeology, Second Series
- **Imprint**: Madras: The Modern Printing Works, Mount Road (First Edition, March 1918)
- **Collection**: `general-heritage`

## Rights & Source Provenance

- **Rights**: S. Krishnaswami Aiyangar (1871–1947). Published 1918: public domain worldwide (US pre-1931; India life + 60; UK/EU life + 70). Edition text and data: CC BY 4.0.
- **Scan**: Internet Archive `beginningsofsout00krisuoft` (University of Toronto copy), 406 leaves rebuilt from continuous-tone JP2 camera scans (`sources/beginnings-south-indian-history-aiyangar-1918.originals.pdf`, SHA-256 `275ea070e41d2fb6b429666d3d797b1753b02b2205349cdf500a0d435b2c93cb` / `book.toml`).

## Extraction & Multi-Script Profile

- **Canonical Run**: `g4h-batch-v1` (`gemini-4-hydrogen`, `reader_profile = "transliteration"`), plus Stage 2.5 450-DPI surgical hotspot verification (`hotspots-g38f-v1`, `gemini-3.8-flash`, `106` crops, `$0.2879`).
- **Scripts**: `Latin` (IAST), `Tamil` (`6,488` chars of Sangam verse extracts), and `Devanagari` (`1,364` chars of Sanskrit epic/purāṇic extracts).
- **Structure**: Note that the author's printed *Appendix* to Chapter VII precedes *Chapter VIII: Conclusion* in the original 1918 volume; preserved in original sequence.

## Diplomatic Ink & Remediation (2026-12-04)

- **Plane-2 Corrections (`corrections/canonical.json`, `6` ops)**: Restored `Niṅṛaśīr` (`p. 223`), baseline period after raised callout `<sup>15</sup>.` (`p. 212`), re-typed 3 non-footnote blocks (`p. 80` Mahābhārata verse attribution -> `body`, `p. 141` *Aham 148* Tamil stanza -> `verse`, `p. 278` Pāṇḍya king-list source note -> `body`), and marked `p0249-b0004` `continues_from_prev = true` for footnote 31's continuation from p. 248.
- **Attested 1918 Compositor Variants (`scan_checks/2026-12-04-audit.json` & `proof_ledger.json`)**:
  - All `7` intra-book diacritic-drift occurrences (`Iraiyanar`, `Kadambu`, `Govindaraja`, etc.) confirmed authentic 1918 print at 450 DPI.
  - Omitted inline callout `2` on PDF p. 59 (printed p. 39), unbacked inline `Chapter VIII 2` on PDF p. 210 (printed p. 190), and nested numbered sub-notes `1, 2` inside continuing footnote 31 on PDF p. 249 (printed p. 229).
