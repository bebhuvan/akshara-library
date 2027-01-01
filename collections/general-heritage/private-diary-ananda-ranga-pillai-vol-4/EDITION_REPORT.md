# Edition Verification & Run Audit — *The Private Diary of Ananda Ranga Pillai, Vol. IV*

- **Book ID**: `private-diary-ananda-ranga-pillai-vol-4` | **Run ID**: `s56-inkcrop-batch-v1` | **Collection**: `general-heritage`
- **Edition Tier**: **`community`** | **Rubric Score**: **`90.0 / 100`** (`community`)
- **Reader**: Read by claude-sonnet-5-6 on 523 of 523 pages. Declared reader profile: transliteration (new readings use claude-sonnet-5-6:ink_crop).
- **Pages**: `523` extracted, `13` blank/tissue, `0` failed (of `536` PDF leaves)
- **Tracked API Spend**: **`$7.1174`** (`71.3%` cached input tokens: `6,876,726` / `9,643,818` in, `591,139` out, `195,055` thoughts)

---

## 1. Quantitative Rubric Breakdown & Highest-Leverage Actions

| Pillar | Score | Deductions |
| :--- | ---: | :--- |
| **1. Structural & Page Completeness** | **22.0 / 25.0** | -3.0: 1 suspected text omission page(s) vs. OCR witness |
| **2. Scholarly Apparatus & Continuation** | **25.0 / 25.0** | Clean (0 deductions) |
| **3. Tabular & Numerical Accuracy** | **25.0 / 25.0** | Clean (0 deductions) |
| **4. Orthographic, Script & Diacritics** | **18.0 / 25.0** | -2.0: 1 intra-book diacritic drift cluster(s); -5.0: 270 `<unclear>` ink span(s) awaiting scan check |

### Recommended Operator Next Actions
- Audit 1 page(s) flagged for low alphabetic coverage vs. OCR witness.
- Standardize or verify 1 proper-noun diacritic drift cluster(s).

---

## 2. Spend, Stage & Model Telemetry

| Pipeline Stage | API Calls | Spend (USD) |
| :--- | ---: | ---: |
| `page_extract_batch` | 523 | `$7.1172` |

- **Final Page Provenance by Model**: `claude-sonnet-5-6`: 523 pp.

---

## 3. High-Attention Verification Signals

- **Sideways Broadside Leaves Auto-Rotated**: `none`
- **Secondary OCR Witness 1-Digit Numeric Near-Misses (`303` — catches smudged dates/figures in prose)**:
  - Leaf `8` `p0008-b0002`: VLM read `011` vs PDF OCR witness `['014', '016', '051']`
  - Leaf `13` `p0013-b0004`: VLM read `1748` vs PDF OCR witness `['1743']`
  - Leaf `54` `p0054-b0006`: VLM read `1743` vs PDF OCR witness `['1740', '1747']`
  - Leaf `54` `p0054-b0006`: VLM read `1746` vs PDF OCR witness `['1740', '1747']`
  - Leaf `70` `p0070-b0004`: VLM read `16,000` vs PDF OCR witness `['10000', '11000']`
  - Leaf `70` `p0070-b0009`: VLM read `1742` vs PDF OCR witness `['1741', '1745']`
  - Leaf `70` `p0070-b0009`: VLM read `1744` vs PDF OCR witness `['1741', '1745']`
  - Leaf `98` `p0098-b0004`: VLM read `500` vs PDF OCR witness `['600']`
  - Leaf `109` `p0109-b0007`: VLM read `351` vs PDF OCR witness `['851']`
  - Leaf `109` `p0109-b0007`: VLM read `358` vs PDF OCR witness `['368']`
  - Leaf `117` `p0117-b0005`: VLM read `349` vs PDF OCR witness `['348']`
  - Leaf `132` `p0132-b0005`: VLM read `1747` vs PDF OCR witness `['1717']`
  - Leaf `142` `p0142-b0007`: VLM read `1742` vs PDF OCR witness `['1744', '1747']`
  - Leaf `155` `p0155-b0005`: VLM read `1730` vs PDF OCR witness `['1738']`
  - Leaf `156` `p0156-b0004`: VLM read `1747` vs PDF OCR witness `['1717']`
  - Leaf `157` `p0157-b0006`: VLM read `1748` vs PDF OCR witness `['1747']`
  - Leaf `159` `p0159-b0005`: VLM read `1745` vs PDF OCR witness `['1741', '1744', '1746']`
  - Leaf `159` `p0159-b0005`: VLM read `437` vs PDF OCR witness `['137']`
  - Leaf `161` `p0161-b0007`: VLM read `1743` vs PDF OCR witness `['1747']`
  - Leaf `163` `p0163-b0007`: VLM read `1741` vs PDF OCR witness `['1711', '1746']`

---

## 4. Structural Stitches, Flyleaf Filtering & Line-Wrap Audit

- **Cross-Page Assembly**: `335` prose joins, `1` split footnotes stitched, `0` multi-page tables unified, `684` total footnotes.
  - Stitched cross-page footnotes: p.372->p.373 (`1`)
- **Suppressed Non-Authorial / Scanner Residue Blocks (`91` — verify no epigraph/dedication was caught)**:
  - Leaf `8` `p0008-b0008` (`scanner_residue`): *"AES Rs 14595--"*
  - Leaf `10` `p0010-b0006` (`noise`): *"———"*
  - Leaf `11` `p0011-b0002` (`noise`): *"———"*
  - Leaf `15` `p0015-b0004` (`noise`): *"b"*
  - Leaf `21` `p0021-b0003` (`noise`): *"—"*
  - Leaf `23` `p0023-b0002` (`noise`): *"—♦—"*
  - Leaf `31` `p0031-b0009` (`noise`): *"2"*
  - Leaf `39` `p0039-b0007` (`noise`): *"3"*
  - Leaf `47` `p0047-b0006` (`noise`): *"4"*
  - Leaf `55` `p0055-b0008` (`noise`): *"5"*
  - Leaf `63` `p0063-b0009` (`noise`): *"6"*
  - Leaf `71` `p0071-b0021` (`noise`): *"7"*
- **Unattested Line-Wrap Hyphenation Decisions (`63` unique words out of `769` total wraps)**: `per-m` (p.9), `valueless` (p.15), `subordinate` (p.17), `execution` (p.19), `manufacture` (p.20), `extends` (p.32), `ordinaire` (p.33), `diplomacy` (p.33), `petitioning` (p.48), `recent-l` (p.49), `recorded` (p.56), `forebodes` (p.57), `sheltered` (p.65), `contradistinction` (p.75), `Pâppana-Pillai` (p.79), `thunderstruck` (p.83), `braided` (p.83), `reconquer` (p.88)

---

## 5. Scripts, Diacritics & Human Corrections

- **Detected Scripts**: `latin`: 570,824 chars, `tamil`: 22 chars
- **Distinct Non-ASCII Glyphs (`63` across `509` leaves)**: · Á Â Ç É Ê Î Ô à á â ç è é ê ë í î ó ô ù û ā ă œ Ś ś உ ஒ க ச ட த ன ம ய ர ற ல ா ி ு ூ ் ḍ ḳ ḷ ḻ Ṅ ṇ Ṛ ṭ „ ⁄ ₁ ₂ ₈ ⅓ ⅔ ⅛
- **Corrections Replayed**: `35` applied, `0` orphaned/unmatched
