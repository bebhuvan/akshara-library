# Ancient India

- **Author**: S. Krishnaswami Aiyangar (M.A., Member of the Royal Asiatic Society)
- **Introduction**: Vincent A. Smith (M.A., I.C.S. retired)
- **Imprint**: London: Luzac & Co., 46 Great Russell Street; Madras: S.P.C.K. Depository, Vepery (printed at the S.P.C.K. Press, Vepery, Madras, 1911)
- **Collection**: `general-heritage`

## Rights & Source Provenance

- **Rights**: S. Krishnaswami Aiyangar (1871–1947), Vincent A. Smith (1848–1920). Published 1911: public domain in the US (pre-1931), India (life + 60, expired 2008), and UK/EU (life + 70, expired 2018). Edition text and data: CC BY 4.0.
- **Scan**: Internet Archive `ancientindia0000unse`, 490 leaves rebuilt from continuous-tone JP2 camera scans (`sources/ancient-india-aiyangar-1911.originals.pdf`, SHA-256 `9f805da35bb9c7efb49bf35aee9a0b174d777db14b2f74ae5deac1abb7ac9efa`). Leaf 490 is the blank red cloth back cover.

## Extraction & Multi-Script Profile

- **Canonical Run**: `g4h-batch-v1` (`gemini-4-hydrogen`, `reader_profile = "transliteration"`), plus Stage 2.5 450-DPI surgical hotspot verification (`hotspots-g38f-v1`, `gemini-3.8-flash`, `212` crops, `$0.6852`).
- **Scripts**: `Latin` (dense IAST/Madras transliteration), `Tamil` (`1,182` chars), and `Devanagari` (`544` chars).
- **Plates & Genealogical Trees**: Sideways foldouts/plates (`fig-002`, `fig-003`, `fig-009`, `fig-010`) verified upright and legible; full-page Wodeyar genealogical tree on PDF p. 109 (`p0109-b0003`) preserved intact.

## Diplomatic Ink & Remediation (2026-12-04)

- **Plane-2 Corrections (`corrections/canonical.json`, `10` ops)**: Fixed turned macron-bar `Chōlanulā` (`p. 176`), overdot/underdot `Perumkuṅṛūr` (`p. 365`) and `Niṅṛa` (`p. 409`), 3-column brace-grouped Āḻvār table alignment (`p. 431`), and 4 scan-verified dropped diacritics caught by 450-DPI hotspot audit (`p. 139` `Kaḍambas`, `p. 146` `Áhavamalla`, `p. 151` fn.1 `Gangaikoṇḍa`, `p. 165` `Kaḍambas` x3).
- **TOC Ditto Restoration**: Frontmatter `CONTENTS` uses `,,` (`II`–`XV`) and unpunctuated `„` (`XVII`–`XIX`) ditto marks; expanded cleanly by compiler `toc_ditto.py` (**P2**).
- **Attested 1911 Compositor Variants (`scan_checks/2026-12-04-audit.json` & `proof_ledger.json`)**:
  - `51` unaccented spellings (`Pratapa`, `Vishnuvardhana`, `Paranar`, `Kulottunga`, `Cholamandalam`, etc.) confirmed verbatim against 250–450 DPI scans.
  - Omitted inline callout `2` on PDF p. 364 (printed p. 340) and omitted leading numeral `2` on `Tuvarai` footnote on PDF p. 382 (printed p. 358).
  - Uninked `a` in Index `K<unclear>a</unclear>narese` (`p0458-b0039`) preserved honestly as `<unclear>`.
