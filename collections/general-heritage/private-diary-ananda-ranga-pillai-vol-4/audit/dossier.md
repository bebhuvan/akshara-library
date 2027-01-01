# The Private Diary of Ananda Ranga Pillai, Vol. IV

- **Authors / Editors**: Ananda Ranga Pillai; edited by Henry Dodwell (Curator, Madras Record Office)
- **Publication Year**: 1916 (`Madras: Government Press`)
- **Period Covered**: 1747–1748 (March 15, 1747 to March 31, 1748)
- **Collection**: `general-heritage`

## Rights & Source Provenance

- **Public Domain**: Original 1916 British India edition (Madras Government Press); out of copyright.
- **Primary Witness**: Internet Archive `the_private_dairy_of_ananda_ranga_pillai_volume4` (`536` PDF leaves: `523` extracted, `13` blank/tissue) — 300-DPI Bangalore Scribe (Servants of Knowledge) RGB continuous-tone JP2 scan of the **Asian Educational Services (AES) Second Reprint (New Delhi, 2006; ISBN `81-206-0181-5`)**. Note: the AES copyright verso (PDF p. 8) misprints `"First Published : Madras, 1922"`; price sticker `"AES Rs 14595-- (set)"` is excluded as `scanner_residue`.
- **Prefatory Note Acknowledgments (PDF p. 9)**: Credits Hon'ble Diwan Bahadur L. D. Swamikannu Pillai (Appendix horoscope translation & notes), Rao Sahib K. Ranga Achariyar, and M.R.Ry. S. Kuppuswami Ayyar.
- **Scripts**: `declared_scripts` updated to `["Latin", "Tamil"]` for Appendix footnote 3 (PDF p. 499 / printed p. 477).

## Diplomatic & Typographic Notes (Wave 2 Audit, 2026-12-31)

- **Digraph Underbars**: `0` combining underbar codepoints (`U+035F`, `U+0332`, `U+0333`, `U+0331`, `U+1E34+U+1E96`) — Dodwell's 1916 simplified-circumflex era.
- **Confirmed Authentic Print Quirks (`scan_checks/2026-12-31-wave2.json`, preserved per `D4`/`D60`)**:
  - PDF p. 20 (`xiv`, `p0020-b0003`): `Ministère des Colonies, C² 15` is a French archival series call number, not a footnote callout.
  - PDF p. 110 (`88`, `p0110-b0004/b0005`): compositor omitted superscript `¹` before `I can neither confirm nor deny this story.`
  - PDF p. 390 (`368`, `p0390-b0005`): rule drawn at foot of page, bottom left blank (compositor omitted footnote `¹` for `February 16.`); `p. 391` clean.
  - PDF p. 403 (`381`, `p0403-b0006`): compositor misprinted `² 15th Mâsi, Prabhava.` for body callout `¹`.
  - PDF p. 34 (`Redḍi`), p. 67 (line 4 `Muhammad ’Alí Khân` with acute `í` alongside circumflex `î` on lines 1 & 7), p. 73 (`Muttiyâlpêttāi`, `Oluḳarai`), p. 161 (`17th Ávani`), p. 237 (`9th Kárttigai`), p. 284 (`1st Mârgaḷi`), p. 372 (`Elias Guillot`; `by á person`), p. 436 (`óne thousand`), p. 499 (`Śrăvaṇa`, `Mârgaḻi`, Tamil quotation), p. 501 (`Śrăvaṇa`, `Ṛishabha`; inverted signature `09` for `60`).
  - All `14` intra-book diacritic drift flags verified authentic unaccented cover/title/Prefatory Note/Introduction/footnote print.
- **Open Minor Issues (No `canonical.json` op yet)**:
  - PDF p. 358 (`336`): printed folio `336` misread as `356` in IR metadata (`set_printed_folio` op not yet implemented).
  - PDF p. 337 (`tbl-004`, `p0337-b0013`): last route row integer before `⅓` is broken/faded (`<unclear>`); `277` `<unclear>` ink spans remain honestly marked pending human scan review (`0%` human-proofed).
- **Corrections Applied (`corrections/canonical.json`, `35` ops: `13` text/type/label + `22` AES `drop_residue`)**: `p. 10` `N.B.` demoted from `footnote` to `body`; `p. 196` `vakíl -> vakîl`; `p. 227` `Hārisankar -> Harisankar`; `p. 232` recovered dropped fn `3`; `p. 269` recovered dropped fn `4`; `p. 373` marked fn continuation `continues_from_prev=true`; `p. 400` recovered empty `ink_crop`-clipped fn `1`; `p. 503` `’ Abd-nl-hai -> ’Abd-ul-hai`; `p. 536` `drop_residue` on AES 2006 back-cover binding emblem.
- **Structure (`chapter_map.json`)**: `18` sections matching printed Frontmatter, Prefatory Note, Introduction, all 13 monthly headings (`March 1747`–`March 1748`), Appendix, and Nominal Index.

### Modern Reprint Wrapper Exclusion (PDF pp. 1–8)
- PDF leaves `1–8` belong to the modern 2006 Asian Educational Services (New Delhi / Chennai / Kolkata) commercial reprint wrapper (modern cover, half-title, newly typeset 2006 AES title leaf, and 2006 copyright/address/ISBN leaf with price-sticker occlusion) and are excluded via `drop_residue` so the published edition opens directly on PDF leaf `9`, the first authentic Madras Government Press page.
