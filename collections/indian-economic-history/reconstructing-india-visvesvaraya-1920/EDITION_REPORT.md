# Edition Verification & Run Audit — *Reconstructing India*

- **Book ID**: `reconstructing-india-visvesvaraya-1920` | **Run ID**: `g4-hydrogen-batch-v1` | **Collection**: `indian-economic-history`
- **Edition Tier**: **`machine_checked`** | **Rubric Score**: **`100.0 / 100`** (`machine_checked`)
- **Reader**: Read by gemini-4-hydrogen on 342 of 342 pages. Declared reader profile: tables (new readings use gemini-4-hydrogen).
- **Pages**: `342` extracted, `10` blank/tissue, `0` failed (of `352` PDF leaves)
- **Tracked API Spend**: **`$4.7178`** (`3.1%` cached input tokens: `124,080` / `3,978,336` in, `262,854` out, `227,364` thoughts)

---

## 1. Quantitative Rubric Breakdown & Highest-Leverage Actions

| Pillar | Score | Deductions |
| :--- | ---: | :--- |
| **1. Structural & Page Completeness** | **25.0 / 25.0** | Clean (0 deductions) |
| **2. Scholarly Apparatus & Continuation** | **25.0 / 25.0** | Clean (0 deductions) |
| **3. Tabular & Numerical Accuracy** | **25.0 / 25.0** | Clean (0 deductions) |
| **4. Orthographic, Script & Diacritics** | **25.0 / 25.0** | Clean (0 deductions) |

### Recommended Operator Next Actions
- Ready to ship as Machine-Checked Edition (no open validator hotspots; 0.9% of pages re-read; 0.0% verified by a person toward Source-Certified).

---

## 2. Spend, Stage & Model Telemetry

| Pipeline Stage | API Calls | Spend (USD) |
| :--- | ---: | ---: |
| `page_extract_batch` | 341 | `$4.6549` |
| `continuation_arbiter_batch` | 22 | `$0.0273` |
| `blind_totals_strip` | 2 | `$0.0228` |
| `primary_quality_retry` | 1 | `$0.0128` |

- **Final Page Provenance by Model**: `gemini-4-hydrogen`: 342 pp.

---

## 3. High-Attention Verification Signals

- **Sideways Broadside Leaves Auto-Rotated**: `none`
- **Secondary OCR Witness 1-Digit Numeric Near-Misses (`2` — catches smudged dates/figures in prose)**:
  - Leaf `38` `p0038-b0012`: VLM read `1917` vs PDF OCR witness `['1913']`
  - Leaf `343` `p0343-b0016`: VLM read `260` vs PDF OCR witness `['261', '262', '290']`

---

## 4. Structural Stitches, Flyleaf Filtering & Line-Wrap Audit

- **Cross-Page Assembly**: `253` prose joins, `0` split footnotes stitched, `0` multi-page tables unified, `7` total footnotes.
- **Suppressed Non-Authorial / Scanner Residue Blocks (`40` — verify no epigraph/dedication was caught)**:
  - Leaf `2` `p0002-b0001` (`scanner_residue`): *"Library bookplate: GIFT OF HORACE W. CARPENTIER / SIGILLVM VNIVERSITATIS CALIFORNIENSIS MD"*
  - Leaf `3` `p0003-b0001` (`scanner_residue`): *"6487"*
  - Leaf `4` `p0004-b0001` (`scanner_residue`): *"Digitized by the Internet Archive in 2007 with funding from Microsoft Corporation"*
  - Leaf `4` `p0004-b0002` (`scanner_residue`): *"http://www.archive.org/details/reconstructingin00visvrich"*
  - Leaf `7` `p0007-b0004` (`scanner_residue`): *"UNIV. OF CALIFORNIA"*
  - Leaf `8` `p0008-b0001` (`scanner_residue`): *"DS480 .45 V5"*
  - Leaf `8` `p0008-b0003` (`scanner_residue`): *"Carpentier"*
  - Leaf `8` `p0008-b0004` (`scanner_residue`): *"Perforated library stamp (mirrored): UNIV. OF CALIFORNIA"*
  - Leaf `9` `p0009-b0006` (`scanner_residue`): *"G. E."*
  - Leaf `9` `p0009-b0007` (`scanner_residue`): *"449978"*
  - Leaf `13` `p0013-b0001` (`scanner_residue`): *"UNIV. OF CALIFORNIA (perforated library stamp)"*
  - Leaf `13` `p0013-b0007` (`noise`): *"B"*
- **Unattested Line-Wrap Hyphenation Decisions (`99` unique words out of `918` total wraps)**: `assigned` (p.13), `fertility` (p.16), `compete` (p.18), `humanitarian` (p.20), `unemployed` (p.21), `undergraduates` (p.22), `steadfast` (p.22), `numbered` (p.34), `challenge` (p.37), `surrounded` (p.38), `proportional` (p.59), `deliberations` (p.63), `completed` (p.64), `confused` (p.71), `Under-Secretary` (p.72), `homogeneity` (p.75), `distrust` (p.88), `thoroughgoing` (p.89)

---

## 5. Scripts, Diacritics & Human Corrections

- **Detected Scripts**: `latin`: 268,054 chars
- **Distinct Non-ASCII Glyphs (`4` across `20` leaves)**: · â é ô
- **Corrections Replayed**: `0` applied, `0` orphaned/unmatched
