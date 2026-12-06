# Sources of Vijayanagar History

- **Editor / Compiler**: S. Krishnaswami Aiyangar (M.A., Professor of Indian History and Archaeology, University of Madras; assisted by A. Rangaswami Sarasvati, B.A.)
- **Series**: The Madras University Historical Series, Vol. I
- **Imprint**: Madras: Published by the University of Madras, 1919
- **Collection**: `general-heritage`

## Rights & Source Provenance

- **Rights**: S. Krishnaswami Aiyangar (1871–1947). Published 1919: public domain worldwide (US pre-1931; India life + 60; UK/EU life + 70). Edition text and data: CC BY 4.0.
- **Scan**: Internet Archive `sourcesofvijayan00krisrich` (UC Berkeley copy), 422 leaves rebuilt from continuous-tone JP2 camera scans (`sources/sources-vijayanagar-history-aiyangar-1919.originals.pdf`), with `backup_archive_ids = ["sourcesofvijayan0000skri"]` (`D31`).
- **Backup-Witness Leaf Rescue (PDF p. 130 / printed p. 106, `D31`)**: Primary `sourcesofvijayan00krisrich` leaf 130 had severe upstream camera CCD sensor striping and black dropouts (`31` `<unclear>` spans); Stage 2.3 streamed leaf 130 (`sourcesofvijayan0000skri_0130.jp2`) via HTTP `Range` from continuous-tone IA copy `sourcesofvijayan0000skri` (`$0.0374`), recovering the obliterated upper Telugu stanza, section heading *35. Pārijātāpaharaṇamu*, and full prose summary (`31 -> 0` `<unclear>` spans, stamped in `ir/blocks.json` provenance).

## Extraction & Five-Script Typography

- **Canonical Run**: `g4h-batch-v1` (`gemini-4-hydrogen`, `reader_profile = "indic_script"`), plus Stage 2.5 450-DPI surgical hotspot verification (`hotspots-g38f-v1`, `gemini-3.8-flash`, `173` crops, `$0.5283`).
- **Scripts (`5` scripts)**: `Latin` (`334,253` chars IAST), `Devanagari` (`72,687` chars Sanskrit *kāvya*/*śāsana* extracts), `Telugu` (`63,813` chars *prabandha*/*kaifiyat* extracts, including archaic `ఴ` on p. 267), `Kannada` (`1,487` chars *Kaṇṭhīrava Narasarāja Vijayam*), and `Tamil` (`478` chars).
- **Layout & Compiler Milestones**:
  - Triggered **`D97`** (`_soft_wrap_long_indic` in `render_typst.py`) so unhyphenated 60+ akṣara Sanskrit colophons (e.g. *Śivatattvaratnākara*, PDF p. 279 / Print PDF p. 255) wrap cleanly without overflow.
  - Triggered **P1** (`NotoSerifTelugu-Regular.ttf` & `NotoSerifKannada-Regular.ttf` WOFF2 subsetting in `house_type.py`), **P2** (`86–87. Do. do.` TOC expansion), and **P3** (preserving all `10` same-page numbered literary extracts `10, 13, 16, 20, 23, 25, 31, 44, 90, 95` so all `100` numbered extracts appear as distinct sections).

## Diplomatic Ink & Remediation (2026-12-04)

- **Plane-2 Corrections (`corrections/canonical.json`, `9` ops)**: Fixed Devanagari `म` (`p. 316`), standard Sanskrit `ो` (`U+094B`) on `pp. 324, 377`, re-typed Genealogical Tree V's rotated explanatory note on `p. 18` (`p0018-b0005`) to `caption`, restored authentic 1919 foul-case `Ibn Batura` on `p. 11`, restored `Bhūpati Uḍayar` on `p. 75`, and restored 3 crisp printed Indic/errata readings at 400 DPI (`p. 13` baseline em-dash `—జి`, `p. 105` Telugu `నహీనునసహుండునై`, `p. 302` Devanagari `निस्साणैस्सममुद्भिराद्भिरजनिर्निणिद्रभावध्रुवं (?)`).
- **Attested 1919 Compositor Variants (`scan_checks/2026-12-04-audit.json` & `proof_ledger.json`)**: `35` unaccented spellings (`Pandya`, `Murti`, `Guntur`, `Nrsimha`, `Pochiraju`, `Subrahmanya`, etc.) confirmed verbatim at 250–450 DPI; `14` `<unclear>` spans across 12 leaves (uninked sorts, pasted slip, librarian strikeout, left-edge crop) preserved honestly.
