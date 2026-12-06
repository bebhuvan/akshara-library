# Edition Verification & Run Audit — *The History of British India*

- **Book ID**: `history-of-british-india-mill-vol-1` | **Run ID**: `g38-batch-v1` | **Collection**: `general-heritage`
- **Edition Tier**: **`machine_checked`** | **Rubric Score**: **`100.0 / 100`** (`machine_checked`)
- **Reader**: Read by gemini-3.8-flash on 587 of 587 pages. Declared reader profile: english_prose_audited (new readings use gemini-3.8-flash, with the book spelling note on prose pages, followed by gemini-4-hydrogen diff-audit).
- **Pages**: `587` extracted, `5` blank/tissue, `0` failed (of `592` PDF leaves)
- **Tracked API Spend**: **`$2.3638`** (`72.7%` cached input tokens: `4,695,413` / `6,460,780` in, `813,560` out, `164` thoughts)

---

## 1. Quantitative Rubric Breakdown & Highest-Leverage Actions

| Pillar | Score | Deductions |
| :--- | ---: | :--- |
| **1. Structural & Page Completeness** | **25.0 / 25.0** | Clean (0 deductions) |
| **2. Scholarly Apparatus & Continuation** | **25.0 / 25.0** | Clean (0 deductions) |
| **3. Tabular & Numerical Accuracy** | **25.0 / 25.0** | Clean (0 deductions) |
| **4. Orthographic, Script & Diacritics** | **25.0 / 25.0** | Clean (0 deductions) |

### Recommended Operator Next Actions
- Ready to ship as Machine-Checked Edition (no open validator hotspots; 18.9% of pages re-read; 0.0% verified by a person toward Source-Certified).

---

## 2. Spend, Stage & Model Telemetry

| Pipeline Stage | API Calls | Spend (USD) |
| :--- | ---: | ---: |
| `page_extract_batch` | 587 | `$2.0619` |
| `continuation_arbiter_batch` | 166 | `$0.3019` |

- **Final Page Provenance by Model**: `gemini-3.8-flash`: 587 pp.

---

## 3. High-Attention Verification Signals

- **Sideways Broadside Leaves Auto-Rotated**: `none`
- **Secondary OCR Witness 1-Digit Numeric Near-Misses (`35` — catches smudged dates/figures in prose)**:
  - Leaf `85` `p0085-b0004`: VLM read `1603` vs PDF OCR witness `['1609', '1613']`
  - Leaf `94` `p0094-b0006`: VLM read `1,600,` vs PDF OCR witness `['1000']`
  - Leaf `106` `p0106-b0010`: VLM read `234` vs PDF OCR witness `['231', '237', '238']`
  - Leaf `115` `p0115-b0005`: VLM read `200,` vs PDF OCR witness `['100']`
  - Leaf `136` `p0136-b0011`: VLM read `454` vs PDF OCR witness `['154']`
  - Leaf `136` `p0136-b0011`: VLM read `462` vs PDF OCR witness `['463']`
  - Leaf `146` `p0146-b0004`: VLM read `1659` vs PDF OCR witness `['1658']`
  - Leaf `152` `p0152-b0004`: VLM read `1662` vs PDF OCR witness `['1663', '1668']`
  - Leaf `153` `p0153-b0004`: VLM read `1663` vs PDF OCR witness `['1664', '1665']`
  - Leaf `161` `p0161-b0004`: VLM read `1663` vs PDF OCR witness `['1665']`
  - Leaf `164` `p0164-b0006`: VLM read `103,` vs PDF OCR witness `['108']`
  - Leaf `165` `p0165-b0005`: VLM read `130,` vs PDF OCR witness `['100', '230']`
  - Leaf `166` `p0166-b0005`: VLM read `150,` vs PDF OCR witness `['100', '110']`
  - Leaf `166` `p0166-b0005`: VLM read `180,` vs PDF OCR witness `['100', '110']`
  - Leaf `166` `p0166-b0005`: VLM read `200,` vs PDF OCR witness `['100']`
  - Leaf `166` `p0166-b0006`: VLM read `342` vs PDF OCR witness `['312']`
  - Leaf `168` `p0168-b0005`: VLM read `202,` vs PDF OCR witness `['102']`
  - Leaf `169` `p0169-b0005`: VLM read `235,` vs PDF OCR witness `['435']`
  - Leaf `169` `p0169-b0005`: VLM read `352,` vs PDF OCR witness `['356', '392']`
  - Leaf `169` `p0169-b0005`: VLM read `461,` vs PDF OCR witness `['361', '451', '465']`

---

## 4. Structural Stitches, Flyleaf Filtering & Line-Wrap Audit

- **Cross-Page Assembly**: `342` prose joins, `100` split footnotes stitched, `0` multi-page tables unified, `900` total footnotes.
  - Stitched cross-page footnotes: p.23->p.24 (`1`), p.24->p.25 (`1`), p.26->p.27 (`1`), p.35->p.36 (`1`), p.39->p.40 (`2`), p.41->p.42 (`1`), p.91->p.92 (`1`), p.110->p.112 (`1`), p.135->p.136 (`3`), p.145->p.146 (`3`), p.154->p.155 (`1`), p.159->p.160 (`1`), p.162->p.163 (`2`), p.163->p.164 (`1`), p.178->p.179 (`1`)
- **Suppressed Non-Authorial / Scanner Residue Blocks (`177` — verify no epigraph/dedication was caught)**:
  - Leaf `1` `p0001-b0001` (`scanner_residue`): *"UNIVERSITY OF TORONTO 3 1761 00898947 7 D"*
  - Leaf `2` `p0002-b0001` (`scanner_residue`): *"University of Toronto Library bookplate: Presented to The Library of the University of Tor"*
  - Leaf `3` `p0003-b0001` (`scanner_residue`): *"Digitized by the Internet Archive in 2013"*
  - Leaf `3` `p0003-b0002` (`scanner_residue`): *"http://archive.org/details/historyofbritis01mill"*
  - Leaf `5` `p0005-b0004` (`noise`): *"—"*
  - Leaf `5` `p0005-b0007` (`noise`): *"—"*
  - Leaf `7` `p0007-b0001` (`scanner_residue`): *"HIn M6454h.2"*
  - Leaf `7` `p0007-b0002` (`scanner_residue`): *"UNIVERSITY OF TORONTO LIBRARY"*
  - Leaf `7` `p0007-b0010` (`scanner_residue`): *"329311 23.7.36"*
  - Leaf `8` `p0008-b0001` (`scanner_residue`): *"Embossed circular library stamp of the University of Toronto Library."*
  - Leaf `8` `p0008-b0002` (`scanner_residue`): *"Faint circular library embossment / stamp outline."*
  - Leaf `9` `p0009-b0015` (`scanner_residue`): *"v1"*
- **Unattested Line-Wrap Hyphenation Decisions (`207` unique words out of `2497` total wraps)**: `definitively` (p.12), `deficiencies` (p.12), `autobiography` (p.16), `candidates` (p.16), `inapplicability` (p.17), `uncongenial` (p.18), `inestimable` (p.23), `discriminated` (p.24), `abondantes` (p.25), `ratiocinations` (p.26), `expansive` (p.33), `complures` (p.39), `contexere` (p.39), `Lieutenant` (p.42), `Edinburgh` (p.42), `fulness` (p.43), `Banjary` (p.49), `caravan` (p.49)

---

## 5. Scripts, Diacritics & Human Corrections

- **Detected Scripts**: `latin`: 904,967 chars, `greek`: 1,901 chars
- **Distinct Non-ASCII Glyphs (`86` across `112` leaves)**: ´ · Æ à á â æ ç è é ê ë í î ô ö ù ú û ę œ ſ ʹ ʽ Α Β Γ Δ Ε Ζ Η Θ Ι Κ Μ Ν Ο Π Σ Τ Ω α β γ δ ε ζ η θ ι κ λ μ ν ξ ο π ρ ς σ
- **Corrections Replayed**: `136` applied, `0` orphaned/unmatched
