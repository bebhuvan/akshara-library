# Edition Verification & Run Audit — *The Private Diary of Ananda Ranga Pillai, Vol. VII*

- **Book ID**: `private-diary-ananda-ranga-pillai-vol-7` | **Run ID**: `s56-inkcrop-batch-v1` | **Collection**: `general-heritage`
- **Edition Tier**: **`community`** | **Rubric Score**: **`92.0 / 100`** (`community`)
- **Reader**: Read by claude-sonnet-5-6 on 495 of 495 pages. Declared reader profile: transliteration (new readings use claude-sonnet-5-6:ink_crop).
- **Pages**: `495` extracted, `9` blank/tissue, `0` failed (of `504` PDF leaves)
- **Tracked API Spend**: **`$6.1058`** (`74.2%` cached input tokens: `6,780,644` / `9,141,079` in, `505,607` out, `174,976` thoughts)

---

## 1. Quantitative Rubric Breakdown & Highest-Leverage Actions

| Pillar | Score | Deductions |
| :--- | ---: | :--- |
| **1. Structural & Page Completeness** | **22.0 / 25.0** | -3.0: 1 suspected text omission page(s) vs. OCR witness |
| **2. Scholarly Apparatus & Continuation** | **25.0 / 25.0** | Clean (0 deductions) |
| **3. Tabular & Numerical Accuracy** | **25.0 / 25.0** | Clean (0 deductions) |
| **4. Orthographic, Script & Diacritics** | **20.0 / 25.0** | -5.0: 101 `<unclear>` ink span(s) awaiting scan check |

### Recommended Operator Next Actions
- Audit 1 page(s) flagged for low alphabetic coverage vs. OCR witness.

---

## 2. Spend, Stage & Model Telemetry

| Pipeline Stage | API Calls | Spend (USD) |
| :--- | ---: | ---: |
| `page_extract_batch` | 495 | `$6.1057` |

- **Final Page Provenance by Model**: `claude-sonnet-5-6`: 495 pp.

---

## 3. High-Attention Verification Signals

- **Sideways Broadside Leaves Auto-Rotated**: `none`
- **Secondary OCR Witness 1-Digit Numeric Near-Misses (`276` — catches smudged dates/figures in prose)**:
  - Leaf `1` `p0001-b0004`: VLM read `1761` vs PDF OCR witness `['1762']`
  - Leaf `25` `p0025-b0006`: VLM read `382` vs PDF OCR witness `['332']`
  - Leaf `161` `p0161-b0006`: VLM read `1751` vs PDF OCR witness `['1750', '1752']`
  - Leaf `202` `p0202-b0007`: VLM read `1746` vs PDF OCR witness `['1740', '1741', '1742']`
  - Leaf `263` `p0263-b0005`: VLM read `1740` vs PDF OCR witness `['1750']`
  - Leaf `288` `p0288-b0005`: VLM read `300` vs PDF OCR witness `['200', '800']`
  - Leaf `289` `p0289-b0004`: VLM read `300` vs PDF OCR witness `['800']`
  - Leaf `289` `p0289-b0004`: VLM read `350` vs PDF OCR witness `['850']`
  - Leaf `302` `p0302-b0006`: VLM read `267` vs PDF OCR witness `['207', '268']`
  - Leaf `311` `p0311-b0005`: VLM read `175` vs PDF OCR witness `['170']`
  - Leaf `311` `p0311-b0005`: VLM read `176` vs PDF OCR witness `['170']`
  - Leaf `328` `p0328-b0006`: VLM read `10,000` vs PDF OCR witness `['15000']`
  - Leaf `345` `p0345-b0006`: VLM read `600` vs PDF OCR witness `['500']`
  - Leaf `351` `p0351-b0008`: VLM read `76,4711` vs PDF OCR witness `['704711']`
  - Leaf `351` `p0351-b0008`: VLM read `24,706` vs PDF OCR witness `['24700']`
  - Leaf `355` `p0355-b0010`: VLM read `385` vs PDF OCR witness `['585']`
  - Leaf `379` `p0379-b0006`: VLM read `119` vs PDF OCR witness `['110']`
  - Leaf `390` `p0390-b0005`: VLM read `1,000` vs PDF OCR witness `['2000', '4000', '5000']`
  - Leaf `390` `p0390-b0005`: VLM read `2,500` vs PDF OCR witness `['2000']`
  - Leaf `390` `p0390-b0007`: VLM read `312` vs PDF OCR witness `['112', '311']`

---

## 4. Structural Stitches, Flyleaf Filtering & Line-Wrap Audit

- **Cross-Page Assembly**: `317` prose joins, `0` split footnotes stitched, `1` multi-page tables unified, `385` total footnotes.
- **Suppressed Non-Authorial / Scanner Residue Blocks (`68` — verify no epigraph/dedication was caught)**:
  - Leaf `8` `p0008-b0008` (`scanner_residue`): *"AES Rs 14595--"*
  - Leaf `9` `p0009-b0002` (`noise`): *"———"*
  - Leaf `17` `p0017-b0005` (`noise`): *"2"*
  - Leaf `25` `p0025-b0009` (`noise`): *"3"*
  - Leaf `35` `p0035-b0002` (`noise`): *"———"*
  - Leaf `43` `p0043-b0006` (`noise`): *"B"*
  - Leaf `51` `p0051-b0005` (`noise`): *"C"*
  - Leaf `59` `p0059-b0007` (`noise`): *"D"*
  - Leaf `67` `p0067-b0006` (`noise`): *"E"*
  - Leaf `83` `p0083-b0007` (`noise`): *"G"*
  - Leaf `91` `p0091-b0006` (`noise`): *"H"*
  - Leaf `99` `p0099-b0005` (`noise`): *"I"*
- **Unattested Line-Wrap Hyphenation Decisions (`59` unique words out of `806` total wraps)**: `deplorable` (p.9), `petitioning` (p.17), `shapeless` (p.19), `legitimacy` (p.19), `politician` (p.23), `populace` (p.24), `purification` (p.28), `backwardness` (p.28), `comparable` (p.30), `opportunism` (p.30), `stilldiscontented` (p.31), `experienced` (p.35), `questioning` (p.37), `dancingdoll` (p.39), `persisted` (p.42), `sweetmeats` (p.42), `stumbling` (p.74), `inconvenience` (p.86)

---

## 5. Scripts, Diacritics & Human Corrections

- **Detected Scripts**: `latin`: 482,372 chars
- **Distinct Non-ASCII Glyphs (`27` across `487` leaves)**: · Á Â Ç Ê Î Û à á â ç è é ê î ï ó ô ú û ā œ Ś ə ḍ Ṅ ṇ
- **Corrections Replayed**: `47` applied, `0` orphaned/unmatched
