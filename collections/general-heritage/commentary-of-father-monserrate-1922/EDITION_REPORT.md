# Edition Verification & Run Audit — *The Commentary of Father Monserrate, S.J., on his Journey to the Court of Akbar*

- **Book ID**: `commentary-of-father-monserrate-1922` | **Run ID**: `g38-batch-v1` | **Collection**: `general-heritage`
- **Edition Tier**: **`machine_checked`** | **Rubric Score**: **`100.0 / 100`** (`machine_checked`)
- **Reader**: Read by gemini-3.8-flash on 296 of 296 pages. Declared reader profile: english_prose (new readings use gemini-3.8-flash, with the book spelling note on prose pages).
- **Pages**: `296` extracted, `12` blank/tissue, `0` failed (of `308` PDF leaves)
- **Tracked API Spend**: **`$1.1246`** (`76.4%` cached input tokens: `2,391,701` / `3,128,563` in, `397,666` out, `0` thoughts)

---

## 1. Quantitative Rubric Breakdown & Highest-Leverage Actions

| Pillar | Score | Deductions |
| :--- | ---: | :--- |
| **1. Structural & Page Completeness** | **25.0 / 25.0** | Clean (0 deductions) |
| **2. Scholarly Apparatus & Continuation** | **25.0 / 25.0** | Clean (0 deductions) |
| **3. Tabular & Numerical Accuracy** | **25.0 / 25.0** | Clean (0 deductions) |
| **4. Orthographic, Script & Diacritics** | **25.0 / 25.0** | Clean (0 deductions) |

### Recommended Operator Next Actions
- Ready to ship as Machine-Checked Edition (no open validator hotspots; 7.8% of pages re-read; 0.0% verified by a person toward Source-Certified).

---

## 2. Spend, Stage & Model Telemetry

| Pipeline Stage | API Calls | Spend (USD) |
| :--- | ---: | ---: |
| `page_extract_batch` | 294 | `$1.0469` |
| `continuation_arbiter_batch` | 27 | `$0.0469` |
| `recitation_retry` | 1 | `$0.0087` |
| `primary_quality_retry` | 1 | `$0.0070` |
| `recitation_band_bot` | 1 | `$0.0063` |
| `recitation_band_top` | 1 | `$0.0040` |
| `page_extract_batch_vetoed` | 1 | `$0.0037` |
| `page_extract_batch_failed` | 1 | `$0.0011` |

- **Final Page Provenance by Model**: `gemini-3.8-flash`: 296 pp.

---

## 3. High-Attention Verification Signals

- **Sideways Broadside Leaves Auto-Rotated**: `none`
- **Retried / Fallback-Rescued Pages (worth a quick scan glance)**:
  - Leaf `268` via `recitation_2band_split` (`gemini-3.8-flash`)
- **Secondary OCR Witness 1-Digit Numeric Near-Misses (`49` — catches smudged dates/figures in prose)**:
  - Leaf `93` `p0093-b0004`: VLM read `1545` vs PDF OCR witness `['1542']`
  - Leaf `103` `p0103-b0004`: VLM read `1585` vs PDF OCR witness `['1580', '1581']`
  - Leaf `109` `p0109-b0003`: VLM read `116` vs PDF OCR witness `['115']`
  - Leaf `109` `p0109-b0005`: VLM read `116` vs PDF OCR witness `['115']`
  - Leaf `110` `p0110-b0008`: VLM read `1584` vs PDF OCR witness `['1583']`
  - Leaf `119` `p0119-b0004`: VLM read `127` vs PDF OCR witness `['128', '129', '227']`
  - Leaf `119` `p0119-b0007`: VLM read `127` vs PDF OCR witness `['128', '129', '227']`
  - Leaf `119` `p0119-b0012`: VLM read `132` vs PDF OCR witness `['130', '131']`
  - Leaf `128` `p0128-b0003`: VLM read `4673` vs PDF OCR witness `['4675']`
  - Leaf `134` `p0134-b0007`: VLM read `155` vs PDF OCR witness `['154']`
  - Leaf `134` `p0134-b0008`: VLM read `157` vs PDF OCR witness `['154']`
  - Leaf `134` `p0134-b0010`: VLM read `155` vs PDF OCR witness `['154']`
  - Leaf `134` `p0134-b0011`: VLM read `156` vs PDF OCR witness `['154']`
  - Leaf `141` `p0141-b0005`: VLM read `170` vs PDF OCR witness `['171', '172']`
  - Leaf `141` `p0141-b0008`: VLM read `170` vs PDF OCR witness `['171', '172']`
  - Leaf `144` `p0144-b0003`: VLM read `174` vs PDF OCR witness `['175', '176', '177']`
  - Leaf `144` `p0144-b0008`: VLM read `174` vs PDF OCR witness `['175', '176', '177']`
  - Leaf `144` `p0144-b0008`: VLM read `108` vs PDF OCR witness `['178']`
  - Leaf `146` `p0146-b0007`: VLM read `186` vs PDF OCR witness `['180', '181']`
  - Leaf `147` `p0147-b0005`: VLM read `183` vs PDF OCR witness `['182']`

---

## 4. Structural Stitches, Flyleaf Filtering & Line-Wrap Audit

- **Cross-Page Assembly**: `198` prose joins, `12` split footnotes stitched, `1` multi-page tables unified, `418` total footnotes.
  - Stitched cross-page footnotes: p.41->p.42 (`18`), p.68->p.69 (`68`), p.90->p.91 (`85`), p.101->p.102 (`100`), p.116->p.117 (`126`), p.124->p.125 (`135`), p.140->p.141 (`169`), p.153->p.154 (`191`), p.186->p.187 (`227`), p.197->p.198 (`241`), p.210->p.211 (`260`), p.248->p.249 (`301`)
- **Suppressed Non-Authorial / Scanner Residue Blocks (`39` — verify no epigraph/dedication was caught)**:
  - Leaf `1` `p0001-b0001` (`scanner_residue`): *"UNIVERSITY OF TORONTO 3 1761 01266494 2"*
  - Leaf `9` `p0009-b0005` (`scanner_residue`): *"Embossed circular library stamp of the University of Toronto Library."*
  - Leaf `9` `p0009-b0007` (`scanner_residue`): *"204964 5.8.26"*
  - Leaf `10` `p0010-b0001` (`scanner_residue`): *"Embossed circular library stamp of the University of Toronto Library."*
  - Leaf `21` `p0021-b0007` (`noise`): *"B"*
  - Leaf `33` `p0033-b0005` (`noise`): *"—"*
  - Leaf `35` `p0035-b0009` (`noise`): *"——————"*
  - Leaf `37` `p0037-b0002` (`noise`): *"═════════"*
  - Leaf `37` `p0037-b0009` (`noise`): *"I"*
  - Leaf `44` `p0044-b0010` (`noise`): *"————"*
  - Leaf `46` `p0046-b0005` (`noise`): *"————"*
  - Leaf `53` `p0053-b0006` (`noise`): *"2"*
- **Unattested Line-Wrap Hyphenation Decisions (`114` unique words out of `751` total wraps)**: `quickened` (p.15), `Machiavellianism` (p.15), `approximation` (p.15), `divergent` (p.16), `fireordeal` (p.17), `overestimated` (p.18), `inquisitiveness` (p.18), `confront` (p.20), `discontented` (p.21), `incorporation` (p.22), `establishing` (p.23), `propensity` (p.24), `propinquity` (p.24), `intercourse` (p.24), `corrective` (p.27), `penuriousness` (p.27), `Mahommadans` (p.28), `Monserratus` (p.29)

---

## 5. Scripts, Diacritics & Human Corrections

- **Detected Scripts**: `latin`: 468,572 chars
- **Distinct Non-ASCII Glyphs (`10` across `27` leaves)**: º Æ æ é ú ā ı ń ̄ ′
- **Corrections Replayed**: `8` applied, `0` orphaned/unmatched
