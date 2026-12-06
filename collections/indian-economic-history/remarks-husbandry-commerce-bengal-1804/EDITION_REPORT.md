# Edition Verification & Run Audit — *Remarks on the Husbandry and Internal Commerce of Bengal*

- **Book ID**: `remarks-husbandry-commerce-bengal-1804` | **Run ID**: `g4-hydrogen-batch-v1` | **Collection**: `indian-economic-history`
- **Edition Tier**: **`machine_checked`** | **Rubric Score**: **`100.0 / 100`** (`machine_checked`)
- **Reader**: Read by gemini-4-hydrogen on 208 of 208 pages. Declared reader profile: historic_print (new readings use gemini-4-hydrogen).
- **Pages**: `208` extracted, `8` blank/tissue, `0` failed (of `216` PDF leaves)
- **Tracked API Spend**: **`$3.3946`** (`1.6%` cached input tokens: `42,176` / `2,626,394` in, `205,807` out, `198,481` thoughts)

---

## 1. Quantitative Rubric Breakdown & Highest-Leverage Actions

| Pillar | Score | Deductions |
| :--- | ---: | :--- |
| **1. Structural & Page Completeness** | **25.0 / 25.0** | Clean (0 deductions) |
| **2. Scholarly Apparatus & Continuation** | **25.0 / 25.0** | Clean (0 deductions) |
| **3. Tabular & Numerical Accuracy** | **25.0 / 25.0** | Clean (0 deductions) |
| **4. Orthographic, Script & Diacritics** | **25.0 / 25.0** | Clean (0 deductions) |

### Recommended Operator Next Actions
- Ready to ship as Machine-Checked Edition (no open validator hotspots; 7.7% of pages re-read; 0.0% verified by a person toward Source-Certified).

---

## 2. Spend, Stage & Model Telemetry

| Pipeline Stage | API Calls | Spend (USD) |
| :--- | ---: | ---: |
| `page_extract_batch` | 206 | `$3.1643` |
| `blind_totals_strip_batch` | 19 | `$0.1094` |
| `continuation_arbiter_batch` | 43 | `$0.0612` |
| `page_extract_batch_vetoed` | 2 | `$0.0302` |
| `primary_quality_retry` | 2 | `$0.0295` |

- **Final Page Provenance by Model**: `gemini-4-hydrogen`: 208 pp.

---

## 3. High-Attention Verification Signals

- **Sideways Broadside Leaves Auto-Rotated**: `none`
- **450-DPI Blind Totals Strip Disagreements (`2`)**:
  - Leaf `29` `p0029-b0010`: full-page `['Bighas of 80 cubits ſquare', '1,314,975']` vs blind-strip `['Bighas of 80 cubits ſquare =', '1,314,975']`
  - Leaf `30` `p0030-b0010`: full-page `['', '24']` vs blind-strip `['<unclear>24,7</unclear>']`
- **Secondary OCR Witness 1-Digit Numeric Near-Misses (`15` — catches smudged dates/figures in prose)**:
  - Leaf `30` `p0030-b0011`: VLM read `41,967` vs PDF OCR witness `['44967']`
  - Leaf `31` `p0031-b0002`: VLM read `94,790,100` vs PDF OCR witness `['94790109']`
  - Leaf `31` `p0031-b0003`: VLM read `94,790,100` vs PDF OCR witness `['94790109']`
  - Leaf `33` `p0033-b0002`: VLM read `1793` vs PDF OCR witness `['1753']`
  - Leaf `34` `p0034-b0006`: VLM read `480` vs PDF OCR witness `['486']`
  - Leaf `36` `p0036-b0003`: VLM read `150,000,000` vs PDF OCR witness `['250000000']`
  - Leaf `36` `p0036-b0005`: VLM read `90,000,000` vs PDF OCR witness `['20000000', '30000000', '60000000']`
  - Leaf `39` `p0039-b0002`: VLM read `5250` vs PDF OCR witness `['5150']`
  - Leaf `141` `p0141-b0011`: VLM read `13,570` vs PDF OCR witness `['13070']`
  - Leaf `145` `p0145-b0004`: VLM read `100` vs PDF OCR witness `['500']`
  - Leaf `149` `p0149-b0004`: VLM read `8,550` vs PDF OCR witness `['6550']`
  - Leaf `149` `p0149-b0006`: VLM read `590` vs PDF OCR witness `['570']`
  - Leaf `149` `p0149-b0008`: VLM read `550` vs PDF OCR witness `['570']`
  - Leaf `189` `p0189-b0002`: VLM read `1764` vs PDF OCR witness `['1763']`
  - Leaf `191` `p0191-b0017`: VLM read `126` vs PDF OCR witness `['156']`

---

## 4. Structural Stitches, Flyleaf Filtering & Line-Wrap Audit

- **Cross-Page Assembly**: `149` prose joins, `7` split footnotes stitched, `2` multi-page tables unified, `85` total footnotes.
  - Stitched cross-page footnotes: p.14->p.15 (`(6)`), p.50->p.51 (`(8)`), p.69->p.70 (`(5)`), p.112->p.113 (`(3)`), p.124->p.125 (`(7)`), p.145->p.146 (`(11)`), p.199->p.200 (`(10)`)
- **Suppressed Non-Authorial / Scanner Residue Blocks (`270` — verify no epigraph/dedication was caught)**:
  - Leaf `1` `p0001-b0001` (`scanner_residue`): *"STORAGE-ITEM MAIN LIBRARY LP9-N22D U.B.C. LIBRARY"*
  - Leaf `2` `p0002-b0001` (`scanner_residue`): *"THE LIBRARY Tuum est THE UNIVERSITY OF BRITISH COLUMBIA"*
  - Leaf `6` `p0006-b0001` (`scanner_residue`): *"Digitized by the Internet Archive in 2010 with funding from University of British Columbia"*
  - Leaf `6` `p0006-b0002` (`scanner_residue`): *"http://www.archive.org/details/remarksonhusband00cole"*
  - Leaf `11` `p0011-b0005` (`noise`): *"ten"*
  - Leaf `13` `p0013-b0008` (`noise`): *"B"*
  - Leaf `13` `p0013-b0009` (`noise`): *"ty"*
  - Leaf `14` `p0014-b0004` (`noise`): *"which"*
  - Leaf `14` `p0014-b0007` (`noise`): *"Bhágirat'hí,"*
  - Leaf `15` `p0015-b0004` (`noise`): *"B 2"*
  - Leaf `15` `p0015-b0005` (`noise`): *"where"*
  - Leaf `16` `p0016-b0005` (`noise`): *"reſpondent"*
- **Unattested Line-Wrap Hyphenation Decisions (`146` unique words out of `1009` total wraps)**: `unpubliſhed` (p.11), `comprehend` (p.13), `undergone` (p.15), `alternately` (p.17), `thunderſtorms` (p.17), `relieved` (p.18), `commences` (p.18), `improperly` (p.20), `fertilized` (p.20), `compound` (p.21), `compoſed` (p.21), `applauſe` (p.23), `quitting` (p.23), `unmoleſted` (p.24), `attracted` (p.25), `Madarin` (p.29), `comprehends` (p.31), `abſtracted` (p.31)

---

## 5. Scripts, Diacritics & Human Corrections

- **Detected Scripts**: `latin`: 198,485 chars
- **Distinct Non-ASCII Glyphs (`18` across `201` leaves)**: à á â è é ì í ù ú û ý ă ć ī œ ŵ ſ ƴ
- **Corrections Replayed**: `20` applied, `0` orphaned/unmatched
