# Edition Verification & Run Audit — *A History of the Sikhs, from the Origin of the Nation to the Battles of the Sutlej*

- **Book ID**: `history-of-the-sikhs-cunningham-1853` | **Run ID**: `g38-loc1853-batch-v1` | **Collection**: `general-heritage`
- **Edition Tier**: **`machine_checked`** | **Rubric Score**: **`100.0 / 100`** (`machine_checked`)
- **Reader**: Read by gemini-3.8-flash on 525 of 525 pages. Declared reader profile: english_prose_audited (new readings use gemini-3.8-flash, with the book spelling note on prose pages, followed by gemini-4-hydrogen diff-audit).
- **Pages**: `525` extracted, `11` blank/tissue, `0` failed (of `536` PDF leaves)
- **Tracked API Spend**: **`$2.6282`** (`77.6%` cached input tokens: `4,351,456` / `5,605,762` in, `980,452` out, `583` thoughts)

---

## 1. Quantitative Rubric Breakdown & Highest-Leverage Actions

| Pillar | Score | Deductions |
| :--- | ---: | :--- |
| **1. Structural & Page Completeness** | **25.0 / 25.0** | Clean (0 deductions) |
| **2. Scholarly Apparatus & Continuation** | **25.0 / 25.0** | Clean (0 deductions) |
| **3. Tabular & Numerical Accuracy** | **25.0 / 25.0** | Clean (0 deductions) |
| **4. Orthographic, Script & Diacritics** | **25.0 / 25.0** | Clean (0 deductions) |

### Recommended Operator Next Actions
- Ready to ship as Machine-Checked Edition (no open validator hotspots; 19.8% of pages re-read; 0.0% verified by a person toward Source-Certified).

---

## 2. Spend, Stage & Model Telemetry

| Pipeline Stage | API Calls | Spend (USD) |
| :--- | ---: | ---: |
| `page_extract_batch` | 519 | `$2.2946` |
| `page_extract` | 12 | `$0.2153` |
| `primary_quality_retry` | 5 | `$0.0433` |
| `blind_totals_strip` | 7 | `$0.0278` |
| `page_extract_batch_vetoed` | 5 | `$0.0220` |
| `recitation_retry` | 1 | `$0.0098` |
| `recitation_band_bot` | 1 | `$0.0095` |
| `recitation_band_top` | 1 | `$0.0048` |
| `page_extract_batch_failed` | 1 | `$0.0011` |

- **Final Page Provenance by Model**: `gemini-3.8-flash`: 525 pp.

---

## 3. High-Attention Verification Signals

- **Sideways Broadside Leaves Auto-Rotated**: `6, 52, 506, 507`
- **Retried / Fallback-Rescued Pages (worth a quick scan glance)**:
  - Leaf `425` via `recitation_2band_split` (`gemini-3.8-flash`)
- **450-DPI Blind Totals Strip Disagreements (`1`)**:
  - Leaf `503` `p0503-b0037`: full-page `['Total', '3,24,75,000']` vs blind-strip `['', '24,00,000']`
- **Secondary OCR Witness 1-Digit Numeric Near-Misses (`74` — catches smudged dates/figures in prose)**:
  - Leaf `34` `p0034-b0030`: VLM read `148` vs PDF OCR witness `['138', '140', '141']`
  - Leaf `44` `p0044-b0025`: VLM read `346` vs PDF OCR witness `['326', '341', '342']`
  - Leaf `45` `p0045-b0014`: VLM read `360` vs PDF OCR witness `['361', '362', '363']`
  - Leaf `49` `p0049-b0010`: VLM read `446` vs PDF OCR witness `['416', '426', '442']`
  - Leaf `55` `p0055-b0013`: VLM read `250,` vs PDF OCR witness `['150', '750']`
  - Leaf `85` `p0085-b0012`: VLM read `183` vs PDF OCR witness `['123']`
  - Leaf `96` `p0096-b0008`: VLM read `147` vs PDF OCR witness `['157']`
  - Leaf `98` `p0098-b0008`: VLM read `1539` vs PDF OCR witness `['1529']`
  - Leaf `129` `p0129-b0003`: VLM read `1708` vs PDF OCR witness `['1705', '1706']`
  - Leaf `135` `p0135-b0007`: VLM read `284` vs PDF OCR witness `['294']`
  - Leaf `135` `p0135-b0007`: VLM read `285` vs PDF OCR witness `['205']`
  - Leaf `152` `p0152-b0004`: VLM read `1761` vs PDF OCR witness `['1762']`
  - Leaf `152` `p0152-b0005`: VLM read `1761` vs PDF OCR witness `['1762']`
  - Leaf `153` `p0153-b0004`: VLM read `1763` vs PDF OCR witness `['1762']`
  - Leaf `164` `p0164-b0004`: VLM read `1767` vs PDF OCR witness `['1768']`
  - Leaf `164` `p0164-b0008`: VLM read `1767` vs PDF OCR witness `['1768']`
  - Leaf `167` `p0167-b0007`: VLM read `1773` vs PDF OCR witness `['1770', '1774', '1777']`
  - Leaf `170` `p0170-b0011`: VLM read `1780` vs PDF OCR witness `['1784', '1785']`
  - Leaf `181` `p0181-b0004`: VLM read `1808` vs PDF OCR witness `['1803', '1805', '1806']`
  - Leaf `189` `p0189-b0004`: VLM read `1809` vs PDF OCR witness `['1805', '1808']`

---

## 4. Structural Stitches, Flyleaf Filtering & Line-Wrap Audit

- **Cross-Page Assembly**: `299` prose joins, `55` split footnotes stitched, `1` multi-page tables unified, `716` total footnotes.
  - Stitched cross-page footnotes: p.72->p.73 (`§`), p.73->p.74 (`*`), p.74->p.75 (`‡`), p.77->p.78 (`‡`), p.78->p.79 (`†`), p.83->p.84 (`*`), p.84->p.85 (`†`), p.85->p.86 (`*`), p.90->p.91 (`‡`), p.96->p.97 (`†`), p.106->p.107 (`§`), p.108->p.109 (`‡`), p.110->p.111 (`§`), p.112->p.113 (`†`), p.128->p.129 (`‡`)
- **Suppressed Non-Authorial / Scanner Residue Blocks (`168` — verify no epigraph/dedication was caught)**:
  - Leaf `2` `p0002-b0001` (`scanner_residue`): *"Library of Congress patterned endpaper."*
  - Leaf `3` `p0003-b0001` (`scanner_residue`): *"Decorative endpaper bearing the repeated seal and watermark pattern of The Library of Cong"*
  - Leaf `9` `p0009-b0010` (`scanner_residue`): *"LIBRARY OF CITY OF"*
  - Leaf `11` `p0011-b0001` (`scanner_residue`): *"210"*
  - Leaf `11` `p0011-b0002` (`scanner_residue`): *"51"*
  - Leaf `11` `p0011-b0006` (`noise`): *"————"*
  - Leaf `11` `p0011-b0010` (`noise`): *"A 3"*
  - Leaf `13` `p0013-b0006` (`noise`): *"A 4"*
  - Leaf `23` `p0023-b0037` (`noise`): *"a"*
  - Leaf `25` `p0025-b0038` (`noise`): *"a 2"*
  - Leaf `27` `p0027-b0048` (`noise`): *"a 3"*
  - Leaf `29` `p0029-b0036` (`noise`): *"a 4"*
- **Unattested Line-Wrap Hyphenation Decisions (`278` unique words out of `3888` total wraps)**: `unblushing` (p.12), `farseeing` (p.15), `Beekameer` (p.19), `beardless` (p.55), `eighteenpence` (p.55), `temperate` (p.56), `moondescended` (p.56), `Kadphises` (p.56), `Momunds` (p.58), `Bundelkhund` (p.59), `Soonam` (p.62), `ploughman` (p.62), `perpetuates` (p.63), `Durd-Durehra` (p.63), `indigent` (p.65), `Christianize` (p.65), `mechanical` (p.67), `diminutive` (p.68)

---

## 5. Scripts, Diacritics & Human Corrections

- **Detected Scripts**: `latin`: 903,696 chars, `greek`: 4 chars, `arabic`: 4 chars
- **Distinct Non-ASCII Glyphs (`48` across `410` leaves)**: º Â Æ à á â ã ä æ è é ê ï ñ ô õ ö û Ā ā ă ĕ ĭ Ō ō ŏ œ ū ŭ η λ π ύ ا ت ح ل Ẽ ẽ „ ⅔ ⅖ ⅗ ⅘ ⎴ ⏟ ︷ ︸
- **Corrections Replayed**: `181` applied, `0` orphaned/unmatched
