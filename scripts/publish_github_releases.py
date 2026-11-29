#!/usr/bin/env python3
"""Upload EPUB, Print PDF, and .originals.pdf camera scan assets to GitHub Releases."""

from __future__ import annotations

import argparse
import json
import os
from pathlib import Path
import subprocess
import sys


def resolve_pipeline_root(cli_root: str | None = None) -> Path:
    lib_root = Path(__file__).resolve().parents[1]
    if cli_root:
        return Path(cli_root).expanduser().resolve()
    env_root = os.environ.get("AKSHARA_PIPELINE_ROOT") or os.environ.get("AKSHARA_NEW_ROOT")
    if env_root:
        return Path(env_root).expanduser().resolve()
    return (lib_root.parent / "akshara_new").resolve()


def _existing_release_assets(repo: str, tag: str) -> set[str] | None:
    res = subprocess.run(
        ["gh", "release", "view", tag, "--repo", repo, "--json", "assets"],
        capture_output=True,
        text=True,
    )
    if res.returncode != 0:
        return None
    data = json.loads(res.stdout or "{}")
    return {str(a["name"]) for a in (data.get("assets") or []) if a.get("name")}


def main() -> None:
    parser = argparse.ArgumentParser(description="Upload EPUB, Print PDF & Originals PDFs to GitHub Releases")
    parser.add_argument("--book", action="append", default=[], help="Book ID(s) to upload/verify (repeatable)")
    parser.add_argument("--pipeline-root", help="Path to akshara_new repository")
    parser.add_argument("--repo", default="bebhuvan/akshara-library", help="Target GitHub repo")
    parser.add_argument("--clobber", action="store_true", help="Re-upload and overwrite assets that already exist on the release")
    parser.add_argument("--verify-only", action="store_true", help="Fail if any expected release or asset is missing")
    parser.add_argument("--dry-run", action="store_true", help="Print commands without executing")
    args = parser.parse_args()

    lib_root = Path(__file__).resolve().parents[1]
    pipeline_root = resolve_pipeline_root(args.pipeline_root)
    catalog = json.loads((lib_root / "catalog.json").read_text(encoding="utf-8"))
    wanted = set(args.book)
    books = [b for b in catalog["books"] if not wanted or b["book_id"] in wanted]

    missing_problems: list[str] = []
    for b in books:
        bid = b["book_id"]
        col = b["collection"]
        ed_dir = pipeline_root / "library" / col / bid
        lib_epub = lib_root / "collections" / col / bid / "epub" / f"{bid}.epub"
        epub_path = lib_epub if lib_epub.is_file() else (ed_dir / "epub" / f"{bid}.epub")
        print_pdf = ed_dir / "print" / f"{bid}.pdf"
        orig_pdf = pipeline_root / "sources" / f"{bid}.originals.pdf"
        candidates = [p for p in (epub_path, print_pdf, orig_pdf) if p.is_file()]

        tag = f"edition-{bid}"
        existing = _existing_release_assets(args.repo, tag)

        if args.verify_only:
            if existing is None:
                missing_problems.append(f"{bid}: missing GitHub release {tag}")
                continue
            for req_name in (f"{bid}.epub", f"{bid}.pdf"):
                if req_name not in existing:
                    missing_problems.append(f"{bid}: release {tag} missing {req_name}")
            if orig_pdf.is_file() and f"{bid}.originals.pdf" not in existing:
                missing_problems.append(f"{bid}: release {tag} missing {bid}.originals.pdf")
            continue

        if not candidates:
            print(f"SKIP {bid}: no release binary assets found under {pipeline_root}")
            continue

        title = f"{b['title']} ({b.get('publication_year') or 'PD'})"
        notes = (
            f"Typeset EPUB 3, Print PDF, and de-blotted Archive.org camera scan backup for `{bid}`.\n\n"
            f"- Tier: `{b['edition_tier']}` ({b['rubric_score']:.1f}/100)\n"
            f"- Online Reader: https://akshara.ink/books/{bid}/\n"
            f"- Proofreading Desk: https://proof.akshara.ink/#book/{bid}\n"
            f"- Open Files & Audit Trail: https://github.com/{args.repo}/tree/main/collections/{col}/{bid}"
        )
        if existing is None:
            assets = [str(p) for p in candidates]
            cmd = ["gh", "release", "create", tag, "--repo", args.repo, "--title", title, "--notes", notes, *assets]
            print(f"[CREATE] {tag}: {', '.join(p.name for p in candidates)}", flush=True)
            if not args.dry_run:
                subprocess.run(cmd, check=True)
        else:
            to_upload = candidates if args.clobber else [p for p in candidates if p.name not in existing]
            if not to_upload:
                continue
            cmd = ["gh", "release", "upload", tag, "--repo", args.repo, "--clobber", *(str(p) for p in to_upload)]
            print(f"[UPLOAD] {tag}: {', '.join(p.name for p in to_upload)}", flush=True)
            if not args.dry_run:
                subprocess.run(cmd, check=True)

    if args.verify_only:
        if missing_problems:
            for item in missing_problems:
                print(f"MISSING: {item}", file=sys.stderr)
            sys.exit(f"{len(missing_problems)} GitHub release problem(s) found.")
        print(f"Verified all {len(books)} GitHub Releases on {args.repo} (EPUB + Print PDF + Scan PDF).")


if __name__ == "__main__":
    main()
