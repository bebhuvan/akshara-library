# Edition Verification & Run Audit — *The Private Diary of Ananda Ranga Pillai, Vol. X*

- **Book ID**: `private-diary-ananda-ranga-pillai-vol-10` | **Run ID**: `s56-inkcrop-batch-v1` | **Collection**: `general-heritage`
- **Edition Tier**: **`community`** | **Rubric Score**: **`95.0 / 100`** (`community`)
- **Reader**: Read by claude-sonnet-5-6 on 454 of 454 pages. Declared reader profile: transliteration (new readings use claude-sonnet-5-6:ink_crop).
- **Pages**: `454` extracted, `0` blank/tissue, `0` failed (of `454` PDF leaves)
- **Tracked API Spend**: **`$5.7586`** (`76.3%` cached input tokens: `6,231,604` / `8,162,968` in, `512,507` out, `180,423` thoughts)

---

## 1. Quantitative Rubric Breakdown & Highest-Leverage Actions

| Pillar | Score | Deductions |
| :--- | ---: | :--- |
| **1. Structural & Page Completeness** | **25.0 / 25.0** | Clean (0 deductions) |
| **2. Scholarly Apparatus & Continuation** | **25.0 / 25.0** | Clean (0 deductions) |
| **3. Tabular & Numerical Accuracy** | **25.0 / 25.0** | Clean (0 deductions) |
| **4. Orthographic, Script & Diacritics** | **20.0 / 25.0** | -5.0: 76 `<unclear>` ink span(s) awaiting scan check |

### Recommended Operator Next Actions
- Ready to ship as Community Edition! Human page-proof coverage is 0.0% (pages re-read 3.5%) toward Source-Certified.

---

## 2. Spend, Stage & Model Telemetry

| Pipeline Stage | API Calls | Spend (USD) |
| :--- | ---: | ---: |
| `page_extract_batch` | 454 | `$5.6702` |
| `backup_witness_swap` | 2 | `$0.0882` |

- **Final Page Provenance by Model**: `claude-sonnet-5-6`: 454 pp.

---

## 3. High-Attention Verification Signals

- **Sideways Broadside Leaves Auto-Rotated**: `none`
- **Secondary OCR Witness 1-Digit Numeric Near-Misses (`218` — catches smudged dates/figures in prose)**:
  - Leaf `3` `p0003-b0008`: VLM read `160` vs PDF OCR witness `['161']`
  - Leaf `3` `p0003-b0009`: VLM read `164` vs PDF OCR witness `['161']`
  - Leaf `3` `p0003-b0010`: VLM read `165` vs PDF OCR witness `['161', '365']`
  - Leaf `3` `p0003-b0011`: VLM read `169` vs PDF OCR witness `['159', '161', '179']`
  - Leaf `3` `p0003-b0012`: VLM read `169` vs PDF OCR witness `['159', '161', '179']`
  - Leaf `3` `p0003-b0014`: VLM read `176` vs PDF OCR witness `['173', '177', '179']`
  - Leaf `3` `p0003-b0017`: VLM read `181` vs PDF OCR witness `['151', '161', '186']`
  - Leaf `3` `p0003-b0027`: VLM read `202` vs PDF OCR witness `['201', '204', '206']`
  - Leaf `3` `p0003-b0037`: VLM read `229` vs PDF OCR witness `['209', '220', '223']`
  - Leaf `3` `p0003-b0038`: VLM read `230` vs PDF OCR witness `['220', '234', '237']`
  - Leaf `3` `p0003-b0039`: VLM read `233` vs PDF OCR witness `['223', '234', '237']`
  - Leaf `3` `p0003-b0047`: VLM read `257` vs PDF OCR witness `['237', '251', '287']`
  - Leaf `3` `p0003-b0048`: VLM read `262` vs PDF OCR witness `['268', '272', '292']`
  - Leaf `3` `p0003-b0049`: VLM read `265` vs PDF OCR witness `['225', '245', '268']`
  - Leaf `3` `p0003-b0060`: VLM read `280` vs PDF OCR witness `['220', '270', '285']`
  - Leaf `3` `p0003-b0061`: VLM read `282` vs PDF OCR witness `['272', '285', '287']`
  - Leaf `3` `p0003-b0067`: VLM read `1757` vs PDF OCR witness `['1756', '7757']`
  - Leaf `3` `p0003-b0086`: VLM read `339` vs PDF OCR witness `['239', '309', '319']`
  - Leaf `3` `p0003-b0087`: VLM read `342` vs PDF OCR witness `['312']`
  - Leaf `3` `p0003-b0088`: VLM read `345` vs PDF OCR witness `['245', '365', '375']`

---

## 4. Structural Stitches, Flyleaf Filtering & Line-Wrap Audit

- **Cross-Page Assembly**: `281` prose joins, `0` split footnotes stitched, `1` multi-page tables unified, `447` total footnotes.
- **Suppressed Non-Authorial / Scanner Residue Blocks (`989` — verify no epigraph/dedication was caught)**:
  - Leaf `1` `p0001-b0001` (`scanner_residue`): *"MINISTRY OF CULTURE · GOVERNMENT OF INDIA सत्यमेव जयते संस्कृति मंत्रालय · भारत सरकार"*
  - Leaf `1` `p0001-b0002` (`scanner_residue`): *"AS003745"*
  - Leaf `1` `p0001-b0003` (`scanner_residue`): *"CSL"*
  - Leaf `1` `p0001-b0012` (`scanner_residue`): *"SECRETARIAT LIBRARY, No. 5043 Date 21.2.30 GOVERNMENT OF INDIA."*
  - Leaf `1` `p0001-b0015` (`noise`): *"—"*
  - Leaf `1` `p0001-b0018` (`scanner_residue`): *"250 33"*
  - Leaf `2` `p0002-b0001` (`scanner_residue`): *"Ministry of Culture, Government of India emblem stamp; संस्कृति मंत्रालय, भारत सरकार; सत्य"*
  - Leaf `2` `p0002-b0002` (`scanner_residue`): *"CSL"*
  - Leaf `2` `p0002-b0004` (`noise`): *"———"*
  - Leaf `3` `p0003-b0105` (`scanner_residue`): *"MINISTRY OF CULTURE · GOVERNMENT OF INDIA · संस्कृति मंत्रालय · भारत सरकार · सत्यमेव जयते"*
  - Leaf `3` `p0003-b0106` (`scanner_residue`): *"CSL"*
  - Leaf `4` `p0004-b0001` (`scanner_residue`): *"MINISTRY OF CULTURE · GOVERNMENT OF INDIA सत्यमेव जयते संस्कृति मंत्रालय · भारत सरकार"*
- **Unattested Line-Wrap Hyphenation Decisions (`99` unique words out of `799` total wraps)**: `muttering` (p.6), `restoration` (p.7), `extraordinary` (p.8), `revnues` (p.10), `inconclusive` (p.17), `elaborate` (p.18), `checking` (p.19), `replacing` (p.20), `superiority` (p.22), `sousmarchands` (p.23), `consequently` (p.36), `exactly` (p.41), `headsurgeon` (p.44), `unwelcome` (p.48), `disrespectfully` (p.50), `privileges` (p.69), `understood` (p.73), `drummers` (p.77)

---

## 5. Scripts, Diacritics & Human Corrections

- **Detected Scripts**: `latin`: 432,524 chars
- **Distinct Non-ASCII Glyphs (`32` across `444` leaves)**: Á Â É Ê Î Û à á â ç è é ê ë î ï ô ù ú û Ā ā ō œ Ḷ Ṅ ậ „ ⁄ ₁ ₆ ⅜
- **Corrections Replayed**: `1` applied, `0` orphaned/unmatched
