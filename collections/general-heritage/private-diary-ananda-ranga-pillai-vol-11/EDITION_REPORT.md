# Edition Verification & Run Audit — *The Private Diary of Ananda Ranga Pillai, Vol. XI*

- **Book ID**: `private-diary-ananda-ranga-pillai-vol-11` | **Run ID**: `s56-inkcrop-batch-v1` | **Collection**: `general-heritage`
- **Edition Tier**: **`community`** | **Rubric Score**: **`92.0 / 100`** (`community`)
- **Reader**: Read by claude-sonnet-5-6 on 512 of 512 pages. Declared reader profile: transliteration (new readings use claude-sonnet-5-6:ink_crop).
- **Pages**: `512` extracted, `8` blank/tissue, `0` failed (of `520` PDF leaves)
- **Tracked API Spend**: **`$6.6096`** (`74.2%` cached input tokens: `7,013,986` / `9,453,896` in, `565,391` out, `197,721` thoughts)

---

## 1. Quantitative Rubric Breakdown & Highest-Leverage Actions

| Pillar | Score | Deductions |
| :--- | ---: | :--- |
| **1. Structural & Page Completeness** | **22.0 / 25.0** | -3.0: 1 suspected text omission page(s) vs. OCR witness |
| **2. Scholarly Apparatus & Continuation** | **25.0 / 25.0** | Clean (0 deductions) |
| **3. Tabular & Numerical Accuracy** | **25.0 / 25.0** | Clean (0 deductions) |
| **4. Orthographic, Script & Diacritics** | **20.0 / 25.0** | -5.0: 119 `<unclear>` ink span(s) awaiting scan check |

### Recommended Operator Next Actions
- Audit 1 page(s) flagged for low alphabetic coverage vs. OCR witness.

---

## 2. Spend, Stage & Model Telemetry

| Pipeline Stage | API Calls | Spend (USD) |
| :--- | ---: | ---: |
| `page_extract_batch` | 512 | `$6.6094` |

- **Final Page Provenance by Model**: `claude-sonnet-5-6`: 512 pp.

---

## 3. High-Attention Verification Signals

- **Sideways Broadside Leaves Auto-Rotated**: `none`
- **Secondary OCR Witness 1-Digit Numeric Near-Misses (`404` — catches smudged dates/figures in prose)**:
  - Leaf `8` `p0008-b0002`: VLM read `26568594` vs PDF OCR witness `['26560594']`
  - Leaf `11` `p0011-b0004`: VLM read `246` vs PDF OCR witness `['247', '248', '249']`
  - Leaf `28` `p0028-b0007`: VLM read `456` vs PDF OCR witness `['454', '458']`
  - Leaf `36` `p0036-b0009`: VLM read `518` vs PDF OCR witness `['618']`
  - Leaf `37` `p0037-b0004`: VLM read `6,000` vs PDF OCR witness `['5000']`
  - Leaf `37` `p0037-b0004`: VLM read `7,000` vs PDF OCR witness `['5000']`
  - Leaf `39` `p0039-b0004`: VLM read `350` vs PDF OCR witness `['150']`
  - Leaf `41` `p0041-b0010`: VLM read `1756` vs PDF OCR witness `['1757']`
  - Leaf `42` `p0042-b0005`: VLM read `4,000` vs PDF OCR witness `['3000']`
  - Leaf `42` `p0042-b0006`: VLM read `6,000` vs PDF OCR witness `['3000']`
  - Leaf `42` `p0042-b0008`: VLM read `5,000` vs PDF OCR witness `['3000']`
  - Leaf `42` `p0042-b0010`: VLM read `15,000` vs PDF OCR witness `['10000']`
  - Leaf `42` `p0042-b0013`: VLM read `73,000` vs PDF OCR witness `['63000']`
  - Leaf `42` `p0042-b0015`: VLM read `4,90,000` vs PDF OCR witness `['430000']`
  - Leaf `42` `p0042-b0016`: VLM read `4,00,000` vs PDF OCR witness `['430000']`
  - Leaf `42` `p0042-b0017`: VLM read `30,000` vs PDF OCR witness `['00000', '10000']`
  - Leaf `43` `p0043-b0006`: VLM read `3,00,000` vs PDF OCR witness `['200000', '500000']`
  - Leaf `46` `p0046-b0005`: VLM read `300` vs PDF OCR witness `['100']`
  - Leaf `46` `p0046-b0008`: VLM read `1756` vs PDF OCR witness `['1757']`
  - Leaf `47` `p0047-b0012`: VLM read `220` vs PDF OCR witness `['221', '290']`

---

## 4. Structural Stitches, Flyleaf Filtering & Line-Wrap Audit

- **Cross-Page Assembly**: `318` prose joins, `0` split footnotes stitched, `2` multi-page tables unified, `858` total footnotes.
- **Suppressed Non-Authorial / Scanner Residue Blocks (`87` — verify no epigraph/dedication was caught)**:
  - Leaf `8` `p0008-b0008` (`scanner_residue`): *"AES Rs 14595--"*
  - Leaf `9` `p0009-b0002` (`noise`): *"———"*
  - Leaf `12` `p0012-b0075` (`noise`): *"—"*
  - Leaf `13` `p0013-b0002` (`noise`): *"———"*
  - Leaf `13` `p0013-b0005` (`noise`): *"B"*
  - Leaf `21` `p0021-b0004` (`noise`): *"c"*
  - Leaf `27` `p0027-b0004` (`noise`): *"———"*
  - Leaf `29` `p0029-b0002` (`noise`): *"—"*
  - Leaf `37` `p0037-b0008` (`noise`): *"2"*
  - Leaf `45` `p0045-b0009` (`noise`): *"3"*
  - Leaf `61` `p0061-b0009` (`noise`): *"5"*
  - Leaf `85` `p0085-b0005` (`noise`): *"8"*
- **Unattested Line-Wrap Hyphenation Decisions (`46` unique words out of `720` total wraps)**: `maternal` (p.14), `sufficient` (p.16), `representatives` (p.16), `undoubtedly` (p.16), `contempt` (p.17), `overthrow` (p.17), `endeavouring` (p.18), `recording` (p.18), `occurrences` (p.25), `hotheaded` (p.26), `Numberless` (p.40), `nutcutter` (p.59), `longstanding` (p.68), `consideration` (p.68), `aforesaid` (p.69), `transportent` (p.87), `independently` (p.93), `enjoying` (p.95)

---

## 5. Scripts, Diacritics & Human Corrections

- **Detected Scripts**: `latin`: 484,170 chars
- **Distinct Non-ASCII Glyphs (`29` across `495` leaves)**: · À Á Â Ç É Ê Î Û à á â ä ç è é ê ë î ô ù ú û Ā ē ō œ Ṅ „
- **Corrections Replayed**: `28` applied, `0` orphaned/unmatched
