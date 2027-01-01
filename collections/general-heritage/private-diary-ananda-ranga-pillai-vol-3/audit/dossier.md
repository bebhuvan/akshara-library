# The Private Diary of Ananda Ranga Pillai, Vol. III

- **Authors / Editors**: Ananda Ranga Pillai; translated and edited by Sir J. Frederick Price, K.C.S.I., assisted by Rao Sahib K. Ranga Achari, B.A. (Superintendent of Madras Record Office — catalogued as `K. Rangachari` in `book.toml` for series uniformity)
- **Publication Year**: 1914 (`Madras: Printed by the Superintendent, Government Press`)
- **Period Covered**: 1746–1747 (October 19th, 1746 to March 14th, 1747)
- **Collection**: `general-heritage`

## Rights & Source Provenance

- **Public Domain**: Published 1914 in British India (Madras Government Press); worldwide public domain.
- **Primary Witness**: Internet Archive `diaryofanandaran03anan` — 400-DPI UCLA / LA Scribe continuous-tone JP2 scan (`522` PDF leaves: `511` extracted, `11` blank/tissue).
- **Title Page Provenance Inscription**: PDF p. 9 bears a faint handwritten note at the top margin in the editor's hand (`p0009-b0015`, excluded from main reading body as non-typeset annotation): *"The last bit of book making work. Completed in my 75th year. Frederick Price June 8th 1915."*

## Diplomatic & Typographic Notes (Wave 1 Audit, 2026-12-31)

- **Digraph Underbar Policy (`U+035F` vs `U+0332` vs `U+1E34+U+1E96`)**: Same 1914 Madras Government Press single horizontal bar under `Kh`/`Gh` digraphs. Extraction emitted `U+035F` (`742` kept across `219` pp.), `U+0332` (`328` kept across `58` pp.), `U+1E34`/`U+1E35`+`U+1E96` (`76`/`1`+`74`, plus `1` `U+0331`), and `2` stray `U+0333` (`K̳h̳ân` on p. 250, corrected to `U+035F` below). Per `D4`/`D60`, **`U+035F` is retained as the canonical diplomatic representation** (no bulk rewrite to `U+0332` despite `EB Garamond` falling back to `Noto Serif` on `U+035F` base glyphs); see Vol. I dossier for the planned series-wide Loop 2 typography follow-up.
- **Confirmed 1914 Print Quirks (preserved per `D4`)**:
  - PDF p. 7 (`p0007-b0001`) & p. 9 (`p0009-b0003`): `ANANDA` printed without circumflex on half-title and title page.
  - PDF p. 104 (`p0104-b0005`): `Desmarets` printed without circumflex in Ch. XXXIII summary.
  - PDF p. 355 (`p0355-b0010`): `Kilinjakuppam` genuinely lacks underdot `ḷ` (even though `Kiḷinjakuppam` appears with underdot earlier on the same page).
  - PDF p. 352 (`p0352-b0004`, printed p. 306): `. . .* Europeans,` shares footnote `* Blank in the original.` at the foot of facing PDF p. 353 (printed p. 307, `p0353-b0011`).
  - PDF p. 100 (`p0100-b0009`): footnote literally prints `Che  i` (dropped lead `ṭṭ` sorts on press); PDF p. 137 (`p0137-b0004`): margin note literally prints `regret o fth Governor.` (damaged/misplaced sort). Both keep honest `<unclear>` markers.
  - All `69` unique flagged `margin_note` diacritic-drift blocks (`74` items, incl. `p0222-b0006` `Vazhudavur`/`Khan`, `p. 176` `M. Barthe-lemy`, `p. 415` `Ananda Ranga Pillai`, `p. 459` `Alattur`) verified on 300-DPI contact sheets / full-page scans as authentic unaccented 1914 margin typesetting (`scan_checks/2026-12-31-wave1.json`).
- **Corrections Applied (`corrections/canonical.json`)**:
  - PDF p. 123 (`p0123-b0007`, printed p. 77): restored full omitted diary page body (`2` margin notes + `2` body paragraphs), clearing severe `suspected_text_omission`.
  - PDF p. 222 (`p0222-b0006`): restored printed circumflex in `M. ’Alî Khan.` (leaving `Vazhudavur` and `Khan` unaccented as printed).
  - PDF p. 250 (`p0250-b0004`): corrected `K̳h̳ân` (`U+0333`) to `K͟hân` (`U+035F`), clearing `script_anomaly`.
  - PDF p. 492 (`p0492-b0004`): removed erroneous footnote `<sup>*</sup>` markup around the literal map reference symbol `*` (parallel to `× × ×` on p. 491; engraved plan sits on PDF p. 490 inside the Appendix section via `chapter_map.json`), clearing `footnote_marker_mismatch`.
- **Open Queue**: `86` `<unclear>` ink spans remain honestly flagged for future scan proofing (`0%` human page sign-off).
