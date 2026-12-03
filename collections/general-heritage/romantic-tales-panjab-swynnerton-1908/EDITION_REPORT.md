# Edition Verification & Run Audit — *Romantic Tales from the Panjab, with Indian Nights' Entertainment*

- **Book ID**: `romantic-tales-panjab-swynnerton-1908` | **Run ID**: `g4-hydrogen-d96-batch-v1` | **Collection**: `general-heritage`
- **Edition Tier**: **`community`** | **Rubric Score**: **`97.0 / 100`** (`community`)
- **Reader**: Read by gemini-4-hydrogen on 466 of 508 pages, gemini-4-neon on 42 of 508 pages. Declared reader profile: transliteration (new readings use gemini-4-hydrogen).
- **Pages**: `508` extracted, `4` blank/tissue, `0` failed (of `512` PDF leaves)
- **Tracked API Spend**: **`$11.4980`** (`7.0%` cached input tokens: `502,548` / `7,217,988` in, `786,264` out, `725,507` thoughts)

---

## 1. Quantitative Rubric Breakdown & Highest-Leverage Actions

| Pillar | Score | Deductions |
| :--- | ---: | :--- |
| **1. Structural & Page Completeness** | **25.0 / 25.0** | Clean (0 deductions) |
| **2. Scholarly Apparatus & Continuation** | **22.0 / 25.0** | -3.0: 1 unresolved footnote callout/body mismatch(es) |
| **3. Tabular & Numerical Accuracy** | **25.0 / 25.0** | Clean (0 deductions) |
| **4. Orthographic, Script & Diacritics** | **25.0 / 25.0** | Clean (0 deductions) |

### Recommended Operator Next Actions
- Resolve 1 unmatched footnote marker(s) via anchor-matched corrections.

---

## 2. Spend, Stage & Model Telemetry

| Pipeline Stage | API Calls | Spend (USD) |
| :--- | ---: | ---: |
| `page_extract_batch` | 507 | `$8.9821` |
| `neon_routing` | 42 | `$1.6127` |
| `crop_span_check` | 311 | `$0.8581` |
| `continuation_arbiter_batch` | 20 | `$0.0329` |
| `primary_quality_retry` | 1 | `$0.0122` |

- **Final Page Provenance by Model**: `gemini-4-hydrogen`: 466 pp., `gemini-4-neon`: 42 pp.

---

## 3. High-Attention Verification Signals

- **Sideways Broadside Leaves Auto-Rotated**: `none`
- **Secondary OCR Witness 1-Digit Numeric Near-Misses (`5` — catches smudged dates/figures in prose)**:
  - Leaf `16` `p0016-b0012`: VLM read `188` vs PDF OCR witness `['178']`
  - Leaf `16` `p0016-b0017`: VLM read `216` vs PDF OCR witness `['212', '213', '214']`
  - Leaf `16` `p0016-b0018`: VLM read `220` vs PDF OCR witness `['221', '230', '270']`
  - Leaf `17` `p0017-b0004`: VLM read `311` vs PDF OCR witness `['313', '314', '316']`
  - Leaf `17` `p0017-b0034`: VLM read `410` vs PDF OCR witness `['400', '430']`

---

## 4. Structural Stitches, Flyleaf Filtering & Line-Wrap Audit

- **Cross-Page Assembly**: `319` prose joins, `0` split footnotes stitched, `0` multi-page tables unified, `110` total footnotes.
- **Suppressed Non-Authorial / Scanner Residue Blocks (`112` — verify no epigraph/dedication was caught)**:
  - Leaf `1` `p0001-b0001` (`scanner_residue`): *"UNIVERSITY OF CALIFORNIA, SAN DIEGO 3 1822 02674 4631"*
  - Leaf `1` `p0001-b0003` (`scanner_residue`): *"ia"*
  - Leaf `2` `p0002-b0001` (`scanner_residue`): *"3/-"*
  - Leaf `3` `p0003-b0001` (`noise`): *"24th. Sept. 24th 1920"*
  - Leaf `3` `p0003-b0002` (`scanner_residue`): *"UNIVERSITY OF CALIFORNIA, SAN DIEGO 3 1822 02674 4631"*
  - Leaf `3` `p0003-b0003` (`noise`): *"R Ellis Roberts,"*
  - Leaf `3` `p0003-b0004` (`scanner_residue`): *"LIBRARY UNIVERSITY OF CALIFORNIA SAN DIEGO"*
  - Leaf `4` `p0004-b0001` (`scanner_residue`): *"Digitized by the Internet Archive in 2007 with funding from Microsoft Corporation"*
  - Leaf `4` `p0004-b0002` (`scanner_residue`): *"http://www.archive.org/details/romantictalesfro00swyniala"*
  - Leaf `7` `p0007-b0001` (`scanner_residue`): *"#598186"*
  - Leaf `7` `p0007-b0002` (`scanner_residue`): *"Circular library presentation stamp"*
  - Leaf `8` `p0008-b0001` (`scanner_residue`): *"Embossed library stamp"*
- **Unattested Line-Wrap Hyphenation Decisions (`81` unique words out of `707` total wraps)**: `Barlow` (p.12), `epigraphists` (p.13), `leisureless` (p.14), `ladycompounder` (p.25), `bullcalf` (p.32), `Dearest` (p.33), `disobedience` (p.38), `fellowmartyr` (p.49), `alarming` (p.51), `ascending` (p.58), `revolving` (p.61), `concealing` (p.71), `heaviness` (p.72), `pelletbow` (p.73), `undeceived` (p.73), `submitted` (p.77), `enforced` (p.77), `weddingbracelet` (p.84)

---

## 5. Scripts, Diacritics & Human Corrections

- **Detected Scripts**: `latin`: 774,575 chars
- **Distinct Non-ASCII Glyphs (`22` across `392` leaves)**: Â É Î Ô Û á â æ è é ê î ô õ ù û ā ī œ Ṇ ṇ ṭ
- **Corrections Replayed**: `8` applied, `0` orphaned/unmatched
