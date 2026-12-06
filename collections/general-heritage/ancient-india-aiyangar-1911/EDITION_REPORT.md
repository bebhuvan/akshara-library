# Edition Verification & Run Audit — *Ancient India*

- **Book ID**: `ancient-india-aiyangar-1911` | **Run ID**: `g4h-batch-v1` | **Collection**: `general-heritage`
- **Edition Tier**: **`community`** | **Rubric Score**: **`99.8 / 100`** (`community`)
- **Reader**: Read by gemini-4-hydrogen on 477 of 477 pages. Declared reader profile: transliteration (new readings use gemini-4-hydrogen).
- **Pages**: `477` extracted, `13` blank/tissue, `0` failed (of `490` PDF leaves)
- **Tracked API Spend**: **`$8.0046`** (`7.1%` cached input tokens: `391,392` / `5,505,059` in, `568,429` out, `546,787` thoughts)

---

## 1. Quantitative Rubric Breakdown & Highest-Leverage Actions

| Pillar | Score | Deductions |
| :--- | ---: | :--- |
| **1. Structural & Page Completeness** | **25.0 / 25.0** | Clean (0 deductions) |
| **2. Scholarly Apparatus & Continuation** | **25.0 / 25.0** | Clean (0 deductions) |
| **3. Tabular & Numerical Accuracy** | **25.0 / 25.0** | Clean (0 deductions) |
| **4. Orthographic, Script & Diacritics** | **24.8 / 25.0** | -0.2: 1 `<unclear>` ink span(s) awaiting scan check |

### Recommended Operator Next Actions
- Ready to ship as Community Edition! Human page-proof coverage is 0.0% (pages re-read 18.0%) toward Source-Certified.

---

## 2. Spend, Stage & Model Telemetry

| Pipeline Stage | API Calls | Spend (USD) |
| :--- | ---: | ---: |
| `page_extract_batch` | 477 | `$7.9773` |
| `continuation_arbiter_batch` | 20 | `$0.0274` |

- **Final Page Provenance by Model**: `gemini-4-hydrogen`: 477 pp.

---

## 3. High-Attention Verification Signals

- **Sideways Broadside Leaves Auto-Rotated**: `162, 163, 394, 395`
- **Secondary OCR Witness 1-Digit Numeric Near-Misses (`146` — catches smudged dates/figures in prose)**:
  - Leaf `75` `p0075-b0003`: VLM read `321` vs PDF OCR witness `['821']`
  - Leaf `84` `p0084-b0006`: VLM read `5,000,000` vs PDF OCR witness `['6000000']`
  - Leaf `86` `p0086-b0006`: VLM read `1800` vs PDF OCR witness `['1300']`
  - Leaf `86` `p0086-b0007`: VLM read `134` vs PDF OCR witness `['184']`
  - Leaf `94` `p0094-b0003`: VLM read `135` vs PDF OCR witness `['185']`
  - Leaf `94` `p0094-b0003`: VLM read `193` vs PDF OCR witness `['113', '173', '199']`
  - Leaf `97` `p0097-b0003`: VLM read `13,682` vs PDF OCR witness `['18682']`
  - Leaf `109` `p0109-b0003`: VLM read `1399` vs PDF OCR witness `['1899']`
  - Leaf `121` `p0121-b0008`: VLM read `304` vs PDF OCR witness `['804']`
  - Leaf `134` `p0134-b0007`: VLM read `136` vs PDF OCR witness `['186']`
  - Leaf `146` `p0146-b0006`: VLM read `136` vs PDF OCR witness `['126', '186']`
  - Leaf `181` `p0181-b0003`: VLM read `1223` vs PDF OCR witness `['1228']`
  - Leaf `182` `p0182-b0004`: VLM read `1300` vs PDF OCR witness `['1800']`
  - Leaf `197` `p0197-b0005`: VLM read `1234` vs PDF OCR witness `['1934']`
  - Leaf `206` `p0206-b0003`: VLM read `300` vs PDF OCR witness `['800']`
  - Leaf `264` `p0264-b0004`: VLM read `1130` vs PDF OCR witness `['1180']`
  - Leaf `269` `p0269-b0005`: VLM read `300` vs PDF OCR witness `['500']`
  - Leaf `273` `p0273-b0004`: VLM read `1173` vs PDF OCR witness `['1178']`
  - Leaf `273` `p0273-b0004`: VLM read `1137` vs PDF OCR witness `['1138', '1187']`
  - Leaf `274` `p0274-b0004`: VLM read `1220` vs PDF OCR witness `['1290']`

---

## 4. Structural Stitches, Flyleaf Filtering & Line-Wrap Audit

- **Cross-Page Assembly**: `283` prose joins, `4` split footnotes stitched, `1` multi-page tables unified, `307` total footnotes.
  - Stitched cross-page footnotes: p.169->p.170 (`2`), p.214->p.215 (`3`), p.238->p.239 (`1`), p.377->p.378 (`5`)
- **Suppressed Non-Authorial / Scanner Residue Blocks (`50` — verify no epigraph/dedication was caught)**:
  - Leaf `1` `p0001-b0001` (`scanner_residue`): *"PUBLIC S.F. LIBRARY"*
  - Leaf `2` `p0002-b0001` (`scanner_residue`): *"Library date due slip (DATE DUE, GAYLORD, PRINTED IN U.S.A., SFPL stamps 1982–1997, handwr"*
  - Leaf `3` `p0003-b0001` (`scanner_residue`): *"SAN FRANCISCO PUBLIC LIBRARY 3 1223 00678 0614"*
  - Leaf `9` `p0009-b0009` (`scanner_residue`): *"S. F. PUBLIC LIBRARY"*
  - Leaf `10` `p0010-b0001` (`scanner_residue`): *"954 K897"*
  - Leaf `10` `p0010-b0002` (`noise`): *"Decorative printer rule"*
  - Leaf `10` `p0010-b0004` (`noise`): *"Decorative printer rule"*
  - Leaf `10` `p0010-b0005` (`scanner_residue`): *"66528"*
  - Leaf `10` `p0010-b0006` (`scanner_residue`): *"Perforated library stamp"*
  - Leaf `10` `p0010-b0007` (`scanner_residue`): *"3 1223 00678 0614"*
  - Leaf `37` `p0037-b0005` (`noise`): *"2"*
  - Leaf `53` `p0053-b0006` (`noise`): *"3"*
- **Unattested Line-Wrap Hyphenation Decisions (`235` unique words out of `1676` total wraps)**: `readable` (p.18), `Gangaikoṇḍapuram` (p.19), `Māhishmatī` (p.20), `primitive` (p.22), `culminating` (p.23), `thoughtful` (p.25), `Daṇḍakāranya` (p.26), `Kaikeyi` (p.26), `administrator` (p.39), `confidence` (p.39), `administering` (p.46), `overturning` (p.57), `platform` (p.59), `temporarily` (p.61), `inflicting` (p.64), `Vengaimanḍalam` (p.65), `highsounding` (p.66), `Nolambavāḍi` (p.67)

---

## 5. Scripts, Diacritics & Human Corrections

- **Detected Scripts**: `latin`: 654,518 chars, `tamil`: 1,182 chars, `devanagari`: 544 chars
- **Distinct Non-ASCII Glyphs (`141` across `442` leaves)**: · È Ñ Ô á â æ è é ê í ï ñ ô ú ü Ā ā Ē ē Ī ī Ō ō Ś ś Ū ū ̤ ̱ ं ः अ आ उ ए क ख ग घ ङ च छ ज ञ ट ठ ड ण त थ द ध न प ब भ म य र
- **Corrections Replayed**: `10` applied, `0` orphaned/unmatched
