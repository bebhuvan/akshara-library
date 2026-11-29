# Edition Verification & Run Audit — *The English Factories in India, 1622–1623*

- **Book ID**: `english-factories-india-1622-1623-vol-02` | **Run ID**: `g4-hydrogen-batch-v1` | **Collection**: `indian-economic-history`
- **Edition Tier**: **`machine_checked`** | **Rubric Score**: **`100.0 / 100`** (`machine_checked`)
- **Reader**: Read by gemini-4-hydrogen on 406 of 431 pages, gemini-3.8-flash on 25 of 431 pages. Declared reader profile: english_prose (new readings use gemini-3.8-flash, with the book spelling note on prose pages).
- **Pages**: `431` extracted, `3` blank/tissue, `0` failed (of `434` PDF leaves)
- **Tracked API Spend**: **`$10.4809`** (`4.3%` cached input tokens: `248,202` / `5,837,914` in, `733,952` out, `522,568` thoughts)

---

## 1. Quantitative Rubric Breakdown & Highest-Leverage Actions

| Pillar | Score | Deductions |
| :--- | ---: | :--- |
| **1. Structural & Page Completeness** | **25.0 / 25.0** | Clean (0 deductions) |
| **2. Scholarly Apparatus & Continuation** | **25.0 / 25.0** | Clean (0 deductions) |
| **3. Tabular & Numerical Accuracy** | **25.0 / 25.0** | Clean (0 deductions) |
| **4. Orthographic, Script & Diacritics** | **25.0 / 25.0** | Clean (0 deductions) |

### Recommended Operator Next Actions
- Ready to ship as Machine-Checked Edition (no open validator hotspots; 3.5% of pages re-read; 0.0% verified by a person toward Source-Certified).

---

## 2. Spend, Stage & Model Telemetry

| Pipeline Stage | API Calls | Spend (USD) |
| :--- | ---: | ---: |
| `page_extract_batch` | 406 | `$7.2154` |
| `recitation_band_top` | 55 | `$1.5347` |
| `tertiary_gemini_rescue` | 25 | `$0.5072` |
| `secondary_gemini_rescue` | 25 | `$0.4334` |
| `recitation_band_bot` | 21 | `$0.2793` |
| `recitation_retry` | 25 | `$0.2164` |
| `page_extract_batch_failed` | 25 | `$0.2149` |
| `page_extract_failed` | 1 | `$0.0208` |
| `continuation_arbiter_batch` | 14 | `$0.0201` |
| `primary_quality_retry` | 1 | `$0.0194` |
| `page_extract` | 1 | `$0.0193` |

- **Final Page Provenance by Model**: `gemini-3.8-flash`: 25 pp., `gemini-4-hydrogen`: 406 pp.

---

## 3. High-Attention Verification Signals

- **Sideways Broadside Leaves Auto-Rotated**: `none`
- **Retried / Fallback-Rescued Pages (worth a quick scan glance)**:
  - Leaf `406` via `recitation_2band_split` (`gemini-3.8-flash`)
  - Leaf `420` via `recitation_2band_split` (`gemini-3.8-flash`)
  - Leaf `430` via `recitation_2band_split` (`gemini-3.8-flash`)

---

## 4. Structural Stitches, Flyleaf Filtering & Line-Wrap Audit

- **Cross-Page Assembly**: `228` prose joins, `4` split footnotes stitched, `0` multi-page tables unified, `310` total footnotes.
  - Stitched cross-page footnotes: p.30->p.31 (`1`), p.57->p.58 (`1`), p.138->p.139 (`1`), p.292->p.293 (`3`)
- **Suppressed Non-Authorial / Scanner Residue Blocks (`79` — verify no epigraph/dedication was caught)**:
  - Leaf `1` `p0001-b0001` (`scanner_residue`): *"RASHTRAPATI BHAVAN LIBRARY Reg. No 846 Vol: II Clas. No. IX - F."*
  - Leaf `18` `p0018-b0005` (`noise`): *"FOSTER II."*
  - Leaf `18` `p0018-b0006` (`noise`): *"b"*
  - Leaf `20` `p0020-b0007` (`noise`): *"b 2"*
  - Leaf `34` `p0034-b0006` (`noise`): *"FOSTER. II."*
  - Leaf `34` `p0034-b0007` (`noise`): *"C"*
  - Leaf `42` `p0042-b0008` (`noise`): *"FOSTER. II."*
  - Leaf `42` `p0042-b0009` (`noise`): *"B"*
  - Leaf `44` `p0044-b0004` (`noise`): *"B 2"*
  - Leaf `58` `p0058-b0009` (`noise`): *"FOSTER. II."*
  - Leaf `58` `p0058-b0010` (`noise`): *"C"*
  - Leaf `60` `p0060-b0009` (`noise`): *"C 2"*
- **Unattested Line-Wrap Hyphenation Decisions (`90` unique words out of `619` total wraps)**: `strenuously` (p.10), `relegated` (p.14), `withdrawing` (p.20), `battleground` (p.24), `affectionate` (p.25), `strengthening` (p.27), `consternation` (p.31), `cashbox` (p.40), `Vangerlee` (p.48), `complymentall` (p.51), `contrye` (p.57), `Cottonwool` (p.64), `Costake` (p.72), `com-m` (p.74), `unhumanly` (p.79), `continuation` (p.82), `imprisonement` (p.82), `satisfaxion` (p.85)

---

## 5. Scripts, Diacritics & Human Corrections

- **Detected Scripts**: `latin`: 768,630 chars
- **Distinct Non-ASCII Glyphs (`25` across `351` leaves)**: à á ã ç é ï ó Ā ā ē Ī ī Ō ō ũ ū ḥ ṭ ′ ⁄ ₉ ⅓ ⅖ ⅛ ⅝
- **Corrections Replayed**: `7` applied, `0` orphaned/unmatched
