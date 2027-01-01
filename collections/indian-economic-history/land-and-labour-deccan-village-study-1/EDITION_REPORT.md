# Edition Verification & Run Audit — *Land and Labour in a Deccan Village*

- **Book ID**: `land-and-labour-deccan-village-study-1` | **Run ID**: `s56-inkcrop-batch-v1` | **Collection**: `indian-economic-history`
- **Edition Tier**: **`community`** | **Rubric Score**: **`97.3 / 100`** (`community`)
- **Reader**: Read by claude-sonnet-5-6 on 208 of 208 pages. Declared reader profile: tables (new readings use claude-sonnet-5-6:ink_crop).
- **Pages**: `208` extracted, `16` blank/tissue, `0` failed (of `224` PDF leaves)
- **Tracked API Spend**: **`$3.3077`** (`73.1%` cached input tokens: `2,800,104` / `3,828,988` in, `338,586` out, `86,426` thoughts)

---

## 1. Quantitative Rubric Breakdown & Highest-Leverage Actions

| Pillar | Score | Deductions |
| :--- | ---: | :--- |
| **1. Structural & Page Completeness** | **25.0 / 25.0** | Clean (0 deductions) |
| **2. Scholarly Apparatus & Continuation** | **25.0 / 25.0** | Clean (0 deductions) |
| **3. Tabular & Numerical Accuracy** | **23.5 / 25.0** | -1.5: 1 ragged table geometry warning(s) |
| **4. Orthographic, Script & Diacritics** | **23.8 / 25.0** | -1.2: 6 `<unclear>` ink span(s) awaiting scan check |

### Recommended Operator Next Actions
- Inspect flagged statistical table cells via akshara review-sheets or Akshara Proofing Studio.

---

## 2. Spend, Stage & Model Telemetry

| Pipeline Stage | API Calls | Spend (USD) |
| :--- | ---: | ---: |
| `page_extract_batch` | 208 | `$3.3076` |

- **Final Page Provenance by Model**: `claude-sonnet-5-6`: 208 pp.

---

## 3. High-Attention Verification Signals

- **Sideways Broadside Leaves Auto-Rotated**: `15, 19, 20, 21, 27, 31, 35, 36, 71, 79, 93, 147, 201, 202, 203, 204, 205, 206, 207, 208, 209`
- **Secondary OCR Witness 1-Digit Numeric Near-Misses (`10` — catches smudged dates/figures in prose)**:
  - Leaf `124` `p0124-b0011`: VLM read `1880` vs PDF OCR witness `['1890']`
  - Leaf `124` `p0124-b0011`: VLM read `1904` vs PDF OCR witness `['1914']`
  - Leaf `124` `p0124-b0017`: VLM read `1910` vs PDF OCR witness `['1914']`
  - Leaf `124` `p0124-b0018`: VLM read `1911` vs PDF OCR witness `['1914']`
  - Leaf `124` `p0124-b0019`: VLM read `1912` vs PDF OCR witness `['1914']`
  - Leaf `124` `p0124-b0020`: VLM read `1913` vs PDF OCR witness `['1914']`
  - Leaf `144` `p0144-b0017`: VLM read `700` vs PDF OCR witness `['100']`
  - Leaf `156` `p0156-b0006`: VLM read `159` vs PDF OCR witness `['459']`
  - Leaf `181` `p0181-b0018`: VLM read `1,660` vs PDF OCR witness `['1600']`
  - Leaf `215` `p0215-b0063`: VLM read `155` vs PDF OCR witness `['115', '135', '151']`

---

## 4. Structural Stitches, Flyleaf Filtering & Line-Wrap Audit

- **Cross-Page Assembly**: `79` prose joins, `0` split footnotes stitched, `9` multi-page tables unified, `31` total footnotes.
- **Suppressed Non-Authorial / Scanner Residue Blocks (`43` — verify no epigraph/dedication was caught)**:
  - Leaf `1` `p0001-b0001` (`scanner_residue`): *"UC-NRLF $B 49 900"*
  - Leaf `5` `p0005-b0001` (`scanner_residue`): *"Digitized by the Internet Archive in 2007"*
  - Leaf `5` `p0005-b0002` (`scanner_residue`): *"http://archive.org/details/landlabourindecc00mannrich"*
  - Leaf `9` `p0009-b0001` (`scanner_residue`): *"PRESENTED BY THE UNIVERSITY OF BOMBAY."*
  - Leaf `9` `p0009-b0004` (`noise`): *"—"*
  - Leaf `9` `p0009-b0008` (`scanner_residue`): *"UNIV. OF CALIFORNIA"*
  - Leaf `9` `p0009-b0009` (`noise`): *"—"*
  - Leaf `9` `p0009-b0011` (`noise`): *"—"*
  - Leaf `10` `p0010-b0001` (`scanner_residue`): *"6 Feb. 18"*
  - Leaf `10` `p0010-b0002` (`scanner_residue`): *"HD879 D4M3"*
  - Leaf `10` `p0010-b0003` (`noise`): *"Printer's flower ornament and double rule"*
  - Leaf `10` `p0010-b0005` (`noise`): *"Double rule and printer's flower ornament"*
- **Unattested Line-Wrap Hyphenation Decisions (`16` unique words out of `129` total wraps)**: `economicagricultural` (p.11), `soil-Scale` (p.31), `measure-m` (p.59), `contributions` (p.64), `infrequent` (p.83), `identifying` (p.87), `foregoing` (p.89), `uncommon` (p.90), `disclosed` (p.97), `correspondence` (p.102), `transplanting` (p.143), `registration` (p.162), `ascertained` (p.179), `unreasonably` (p.183), `proximity` (p.185), `hereditary` (p.196)

---

## 5. Scripts, Diacritics & Human Corrections

- **Detected Scripts**: `latin`: 228,401 chars, `devanagari`: 8 chars
- **Distinct Non-ASCII Glyphs (`31` across `35` leaves)**: · º Á á æ œ ं क झ ड ब र व स ा ु ो ३ „ ′ ″ ⅓ ⅔ ⅛ ⅜ ■ □ ▲ △ ○ ●
- **Corrections Replayed**: `50` applied, `0` orphaned/unmatched
