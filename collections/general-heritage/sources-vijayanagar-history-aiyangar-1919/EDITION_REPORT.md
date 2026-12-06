# Edition Verification & Run Audit — *Sources of Vijayanagar History*

- **Book ID**: `sources-vijayanagar-history-aiyangar-1919` | **Run ID**: `g4h-batch-v1` | **Collection**: `general-heritage`
- **Edition Tier**: **`community`** | **Rubric Score**: **`97.2 / 100`** (`community`)
- **Reader**: Read by gemini-4-hydrogen on 416 of 418 pages, gemini-3.8-flash on 2 of 418 pages. Declared reader profile: indic_script (new readings use gemini-4-hydrogen).
- **Pages**: `418` extracted, `4` blank/tissue, `0` failed (of `422` PDF leaves)
- **Tracked API Spend**: **`$7.8329`** (`2.6%` cached input tokens: `126,972` / `4,833,038` in, `601,476` out, `545,670` thoughts)

---

## 1. Quantitative Rubric Breakdown & Highest-Leverage Actions

| Pillar | Score | Deductions |
| :--- | ---: | :--- |
| **1. Structural & Page Completeness** | **25.0 / 25.0** | Clean (0 deductions) |
| **2. Scholarly Apparatus & Continuation** | **25.0 / 25.0** | Clean (0 deductions) |
| **3. Tabular & Numerical Accuracy** | **25.0 / 25.0** | Clean (0 deductions) |
| **4. Orthographic, Script & Diacritics** | **22.2 / 25.0** | -2.8: 14 `<unclear>` ink span(s) awaiting scan check |

### Recommended Operator Next Actions
- Ready to ship as Community Edition! Human page-proof coverage is 0.0% (pages re-read 12.7%) toward Source-Certified.

---

## 2. Spend, Stage & Model Telemetry

| Pipeline Stage | API Calls | Spend (USD) |
| :--- | ---: | ---: |
| `page_extract_batch` | 416 | `$7.7398` |
| `backup_witness_swap` | 1 | `$0.0374` |
| `tertiary_gemini_rescue` | 2 | `$0.0278` |
| `page_extract_batch_failed` | 2 | `$0.0172` |
| `continuation_arbiter_batch` | 6 | `$0.0108` |

- **Final Page Provenance by Model**: `gemini-3.8-flash`: 2 pp., `gemini-4-hydrogen`: 416 pp.

---

## 3. High-Attention Verification Signals

- **Sideways Broadside Leaves Auto-Rotated**: `15, 17, 18`
- **Secondary OCR Witness 1-Digit Numeric Near-Misses (`107` — catches smudged dates/figures in prose)**:
  - Leaf `12` `p0012-b0004`: VLM read `138` vs PDF OCR witness `['108']`
  - Leaf `12` `p0012-b0004`: VLM read `158` vs PDF OCR witness `['108']`
  - Leaf `13` `p0013-b0016`: VLM read `111` vs PDF OCR witness `['131']`
  - Leaf `13` `p0013-b0021`: VLM read `155` vs PDF OCR witness `['105', '152', '158']`
  - Leaf `14` `p0014-b0010`: VLM read `241` vs PDF OCR witness `['281']`
  - Leaf `21` `p0021-b0043`: VLM read `129` vs PDF OCR witness `['109']`
  - Leaf `22` `p0022-b0004`: VLM read `143` vs PDF OCR witness `['149', '243']`
  - Leaf `22` `p0022-b0005`: VLM read `143` vs PDF OCR witness `['149', '243']`
  - Leaf `22` `p0022-b0006`: VLM read `144` vs PDF OCR witness `['149', '154']`
  - Leaf `22` `p0022-b0007`: VLM read `146` vs PDF OCR witness `['149', '176']`
  - Leaf `22` `p0022-b0009`: VLM read `151` vs PDF OCR witness `['152', '154', '181']`
  - Leaf `22` `p0022-b0012`: VLM read `155` vs PDF OCR witness `['152', '154']`
  - Leaf `22` `p0022-b0013`: VLM read `156` vs PDF OCR witness `['152', '154', '176']`
  - Leaf `22` `p0022-b0014`: VLM read `158` vs PDF OCR witness `['152', '154']`
  - Leaf `22` `p0022-b0017`: VLM read `178` vs PDF OCR witness `['170', '176']`
  - Leaf `22` `p0022-b0020`: VLM read `194` vs PDF OCR witness `['154', '190']`
  - Leaf `22` `p0022-b0025`: VLM read `212` vs PDF OCR witness `['202', '211', '213']`
  - Leaf `22` `p0022-b0039`: VLM read `241` vs PDF OCR witness `['211', '221', '231']`
  - Leaf `43` `p0043-b0003`: VLM read `1612` vs PDF OCR witness `['1610', '1614']`
  - Leaf `390` `p0390-b0022`: VLM read `113` vs PDF OCR witness `['103', '112', '117']`

---

## 4. Structural Stitches, Flyleaf Filtering & Line-Wrap Audit

- **Cross-Page Assembly**: `121` prose joins, `0` split footnotes stitched, `1` multi-page tables unified, `96` total footnotes.
- **Suppressed Non-Authorial / Scanner Residue Blocks (`205` — verify no epigraph/dedication was caught)**:
  - Leaf `2` `p0002-b0001` (`scanner_residue`): *"Handwritten pencil annotation: 120"*
  - Leaf `2` `p0002-b0002` (`scanner_residue`): *"Handwritten pencil signature: Carpentier"*
  - Leaf `3` `p0003-b0001` (`scanner_residue`): *"Catal. p. 88."*
  - Leaf `3` `p0003-b0002` (`scanner_residue`): *"Good"*
  - Leaf `3` `p0003-b0003` (`scanner_residue`): *"University of Madras. Presentation Copy issued By the Order of the Syndicate. SENATE HOUSE"*
  - Leaf `4` `p0004-b0002` (`noise`): *"—"*
  - Leaf `4` `p0004-b0008` (`scanner_residue`): *"University of California bookplate: GIFT OF HORACE W. CARPENTIER / SIGILLVM VNIVERSITATIS "*
  - Leaf `5` `p0005-b0002` (`noise`): *"—"*
  - Leaf `7` `p0007-b0004` (`noise`): *"—"*
  - Leaf `7` `p0007-b0005` (`scanner_residue`): *"UNIV. OF CALIFORNIA"*
  - Leaf `8` `p0008-b0001` (`scanner_residue`): *"DS 419 K7"*
  - Leaf `8` `p0008-b0002` (`scanner_residue`): *"Carpentier"*
- **Unattested Line-Wrap Hyphenation Decisions (`110` unique words out of `655` total wraps)**: `Dharmāsanam` (p.11), `Raghunatha` (p.14), `abhyudayam` (p.26), `perpetrated` (p.30), `devotional` (p.30), `expressions` (p.31), `carrying` (p.34), `encroachments` (p.37), `abdication` (p.39), `missionaries` (p.41), `independently` (p.43), `Kodanḍarāma` (p.46), `vicissitudes` (p.64), `enbankment` (p.69), `दन-प` (p.73), `प-जयस` (p.77), `ADHVARA-TANTRA` (p.77), `ण-नमक` (p.90)

---

## 5. Scripts, Diacritics & Human Corrections

- **Detected Scripts**: `latin`: 334,125 chars, `devanagari`: 72,687 chars, `telugu`: 63,865 chars, `kannada`: 1,487 chars, `tamil`: 478 chars, `other`: 1 chars
- **Distinct Non-ASCII Glyphs (`275` across `408` leaves)**: · Á Â Ä Î á æ é í ñ ô ú ü Ā ā Ē ē Ī ī Ō ō œ Ś ś Ū ū ं ः अ आ इ ई उ ऊ ऋ ए ऐ ओ औ क ख ग घ ङ च छ ज झ ञ ट ठ ड ढ ण त थ द ध न प
- **Corrections Replayed**: `9` applied, `0` orphaned/unmatched
