# Edition Verification & Run Audit — *India and the Tariff Problem*

- **Book ID**: `india-and-the-tariff-problem-lees-smith-1909` | **Run ID**: `g4-hydrogen-batch-v1` | **Collection**: `indian-economic-history`
- **Edition Tier**: **`machine_checked`** | **Rubric Score**: **`100.0 / 100`** (`machine_checked`)
- **Reader**: Read by gemini-4-hydrogen on 140 of 140 pages. Declared reader profile: tables (new readings use gemini-4-hydrogen).
- **Pages**: `140` extracted, `10` blank/tissue, `0` failed (of `150` PDF leaves)
- **Tracked API Spend**: **`$2.0256`** (`3.5%` cached input tokens: `57,344` / `1,623,242` in, `122,649` out, `104,469` thoughts)

---

## 1. Quantitative Rubric Breakdown & Highest-Leverage Actions

| Pillar | Score | Deductions |
| :--- | ---: | :--- |
| **1. Structural & Page Completeness** | **25.0 / 25.0** | Clean (0 deductions) |
| **2. Scholarly Apparatus & Continuation** | **25.0 / 25.0** | Clean (0 deductions) |
| **3. Tabular & Numerical Accuracy** | **25.0 / 25.0** | Clean (0 deductions) |
| **4. Orthographic, Script & Diacritics** | **25.0 / 25.0** | Clean (0 deductions) |

### Recommended Operator Next Actions
- Ready to ship as Machine-Checked Edition (no open validator hotspots; 4.3% of pages re-read; 0.0% verified by a person toward Source-Certified).

---

## 2. Spend, Stage & Model Telemetry

| Pipeline Stage | API Calls | Spend (USD) |
| :--- | ---: | ---: |
| `page_extract_batch` | 140 | `$2.0059` |
| `blind_totals_strip` | 1 | `$0.0114` |
| `continuation_arbiter_batch` | 6 | `$0.0083` |

- **Final Page Provenance by Model**: `gemini-4-hydrogen`: 140 pp.

---

## 3. High-Attention Verification Signals

- **Sideways Broadside Leaves Auto-Rotated**: `none`
- **450-DPI Blind Totals Strip Disagreements (`1`)**:
  - Leaf `106` `p0106-b0018`: full-page `['', '£8,004,0001']` vs blind-strip `['£8,004,000<sup>1</sup>']`
- **Secondary OCR Witness 1-Digit Numeric Near-Misses (`16` — catches smudged dates/figures in prose)**:
  - Leaf `50` `p0050-b0006`: VLM read `1906` vs PDF OCR witness `['1908']`
  - Leaf `50` `p0050-b0006`: VLM read `156` vs PDF OCR witness `['154']`
  - Leaf `50` `p0050-b0006`: VLM read `184` vs PDF OCR witness `['154']`
  - Leaf `57` `p0057-b0004`: VLM read `3,200,000` vs PDF OCR witness `['3900000']`
  - Leaf `60` `p0060-b0004`: VLM read `1900` vs PDF OCR witness `['1906', '1908']`
  - Leaf `103` `p0103-b0006`: VLM read `1805` vs PDF OCR witness `['1885']`
  - Leaf `126` `p0126-b0006`: VLM read `173` vs PDF OCR witness `['176']`
  - Leaf `126` `p0126-b0006`: VLM read `177` vs PDF OCR witness `['176']`
  - Leaf `126` `p0126-b0006`: VLM read `179` vs PDF OCR witness `['149', '176']`
  - Leaf `134` `p0134-b0046`: VLM read `111` vs PDF OCR witness `['112']`
  - Leaf `135` `p0135-b0028`: VLM read `110` vs PDF OCR witness `['100', '111', '112']`
  - Leaf `135` `p0135-b0028`: VLM read `110` vs PDF OCR witness `['100', '111', '112']`
  - Leaf `135` `p0135-b0028`: VLM read `110` vs PDF OCR witness `['100', '111', '112']`
  - Leaf `135` `p0135-b0039`: VLM read `110` vs PDF OCR witness `['100', '111', '112']`
  - Leaf `136` `p0136-b0006`: VLM read `110` vs PDF OCR witness `['100', '112', '120']`
  - Leaf `136` `p0136-b0006`: VLM read `111` vs PDF OCR witness `['101', '112']`

---

## 4. Structural Stitches, Flyleaf Filtering & Line-Wrap Audit

- **Cross-Page Assembly**: `75` prose joins, `2` split footnotes stitched, `1` multi-page tables unified, `95` total footnotes.
  - Stitched cross-page footnotes: p.49->p.50 (`2`), p.56->p.57 (`2`)
- **Suppressed Non-Authorial / Scanner Residue Blocks (`39` — verify no epigraph/dedication was caught)**:
  - Leaf `2` `p0002-b0001` (`scanner_residue`): *"LIBRARY OF THE University of California. Class"*
  - Leaf `4` `p0004-b0001` (`scanner_residue`): *"Digitized by the Internet Archive in 2008 with funding from Microsoft Corporation"*
  - Leaf `4` `p0004-b0002` (`scanner_residue`): *"http://www.archive.org/details/indiatariffprobl00leesrich"*
  - Leaf `6` `p0006-b0002` (`noise`): *"—"*
  - Leaf `6` `p0006-b0004` (`noise`): *"—"*
  - Leaf `7` `p0007-b0004` (`noise`): *"========================================"*
  - Leaf `9` `p0009-b0005` (`scanner_residue`): *"LIBRARY OF THE UNIVERSITY OF CALIFORNIA"*
  - Leaf `17` `p0017-b0001` (`scanner_residue`): *"LIBRARY OF THE UNIVERSITY OF CALIFORNIA"*
  - Leaf `17` `p0017-b0007` (`noise`): *"I.T.P."*
  - Leaf `17` `p0017-b0008` (`noise`): *"B"*
  - Leaf `19` `p0019-b0004` (`noise`): *"B 2"*
  - Leaf `31` `p0031-b0001` (`scanner_residue`): *"OF CALIFORNIA"*
- **Unattested Line-Wrap Hyphenation Decisions (`51` unique words out of `229` total wraps)**: `denominations` (p.5), `prescribed` (p.5), `Presidency` (p.20), `profoundly` (p.21), `abundant` (p.23), `outbreak` (p.23), `impassable` (p.23), `subsistence` (p.25), `vicissitudes` (p.28), `seventeenth` (p.29), `abundance` (p.29), `commands` (p.29), `hereditary` (p.31), `disappointing` (p.35), `prosperous` (p.36), `exchanges` (p.37), `unwillingness` (p.41), `inefficiency` (p.43)

---

## 5. Scripts, Diacritics & Human Corrections

- **Detected Scripts**: `latin`: 111,693 chars
- **Distinct Non-ASCII Glyphs (`3` across `3` leaves)**: à æ é
- **Corrections Replayed**: `0` applied, `0` orphaned/unmatched
