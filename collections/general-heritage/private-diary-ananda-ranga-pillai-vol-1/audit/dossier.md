# The Private Diary of Ananda Ranga Pillai, Vol. I

- **Authors / Editors**: Ananda Ranga Pillai; translated and edited by Sir J. Frederick Price, K.C.S.I., assisted by K. Rangachari, B.A. (Superintendent of Records, Government Secretariat, Fort St. George)
- **Publication Year**: 1904 (`Madras: Printed by the Superintendent, Government Press`)
- **Period Covered**: 1736–1746 (September 6th, 1736 to April 22nd, 1746)
- **Collection**: `general-heritage`

## Rights & Source Provenance

- **Public Domain**: Published 1904 in British India (Madras Government Press); worldwide public domain.
- **Primary Witness**: Internet Archive `privatediaryofan01ananuoft` — 400-DPI University of Toronto Scribe continuous-tone JP2 scan (`500` PDF leaves: `492` extracted, `8` blank/tissue).
- **Title Page Note**: PDF p. 11 confirms K. Rangachari, B.A., as assistant editor (added to `book.toml` `authors` in Wave 1). Embossed library stamp and handwritten accession mark `90167 / 14/8/08.` are excluded as `scanner_residue`.

## Diplomatic & Typographic Notes (Wave 1 Audit, 2026-12-31)

- **Digraph Underbar Policy (`U+035F` vs `U+0332` vs `U+1E34+U+1E96`)**: The 1904 Madras Government Press prints a single continuous horizontal bar beneath digraphs (`Kh`, `Gh`, `kh`, `KH`), semantically matching **`U+035F`** (`COMBINING DOUBLE MACRON BELOW`, e.g., `K͟hân`). Across Vol. I, extraction emitted three competing encodings for this identical printed mark: `U+035F` (`232` total / `221` kept across `81` pp.), `U+0332` (`171` / `167` across `25` pp.), and `U+1E34+U+1E96` (`13` / `12` across `6` pp., plus `1` `U+0331` in running header p. 357). Font inspection shows `EB Garamond` lacks `U+035F` (falling back to `Noto Serif` on the `K` base glyph only), while `U+0332` renders natively in `EB Garamond`. Per `D4`/`D60`, **`U+035F` is preserved as the canonical diplomatic representation** in `BookAST` (no bulk rewrite to `U+0332`); harmonizing `U+035F` shaping/fallback in `EB Garamond` is logged as a future series-wide Loop 2 typography follow-up across Vols. 1–12.
- **Confirmed 1904 Print Quirks (preserved per `D4`)**:
  - PDF p. 332 (printed p. 282, `tbl-009` `p0332-b0014`): printed total **`2,104 | 0`** pagodas/fanams; exact line-item sum across pp. 331–332 is `2,100` pagodas `36` fanams (`2,101` pagodas `12` fanams at `24` fanams/pagoda). Verified blind at 200/300 DPI.
  - PDF p. 188 (printed p. 138, `p0188-b0006`): `Margazhi` genuinely lacks circumflex in 1904 italic print.
  - PDF p. 494 (printed p. 444, `p0494-b0031`): `Villebague, de lá, M.` genuinely prints acute `á`.
  - All `77` unique flagged `margin_note` diacritic-drift blocks (`87` items) verified on 300-DPI contact sheets as authentic unaccented 1904 margin-note typesetting (`scan_checks/2026-12-31-wave1.json`).
  - PDF p. 139 (`p0139-b0005` `162 20 0` lightly inked `0`), p. 204 (faded margin letters in `q[u]an-tity` and `dec[l]aring,`), and p. 336 (`p0336-b0001` clipped `2` in `286`) remain honestly marked `<unclear>` alongside the rest of the `<unclear>` queue (`0%` human page sign-off).
- **Corrections Applied (`corrections/canonical.json`)**:
  - PDF p. 51 (`p0051-b0005`): restored printed underdots in `Mâdavarâya Piḷḷai` and `Poṭṭi Pattan`.
  - PDF p. 63 (`p0063-b0010`): restored silently dropped bottom diary entry (`27th March 1737`) and its margin note (`She sails for Manilla.`).
  - PDF p. 228 (`p0228-b0005`): restored printed underdots in `Cheṭṭis`.
