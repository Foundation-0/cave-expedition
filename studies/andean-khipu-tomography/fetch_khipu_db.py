#!/usr/bin/env python3
"""Pinned pure-stdlib fetcher for the MIT-licensed Open Khipu Repository SQLite database.

Downloads `data/khipu.db` directly from `khipulab/open-khipu-repository` at the immutable commit
`4039ca51f4de661d80d0160596309c983a62a9c7` (Zenodo DOI `10.5281/zenodo.18025748`), verifies
exact byte size (`39,170,048` B) and SHA-256 before atomic install into `data/khipu.db`.

Zero external dependencies, zero AST floats, zero bare asserts.
"""

from __future__ import annotations

import argparse
import hashlib
import hmac
import json
import os
from pathlib import Path
import sys
import tempfile
import urllib.request
from typing import Optional, Sequence

OKR_COMMIT_SHA = "4039ca51f4de661d80d0160596309c983a62a9c7"
OKR_RAW_URL = (
    "https://raw.githubusercontent.com/khipulab/open-khipu-repository/"
    f"{OKR_COMMIT_SHA}/data/khipu.db"
)
OKR_KHIPU_DB_BYTES = 39_170_048
OKR_KHIPU_DB_SHA256 = "607913034a0f478c5c792025d0c3cab8a9a8f05223ed6bc9c2990122a8c1c4db"
CHUNK_BYTES = 65_536


class FetchError(RuntimeError):
    """Typed fail-closed error for pinned OKR khipu.db download."""


def _sha256_and_size(path: Path) -> tuple[str, int]:
    if path.is_symlink() or not path.is_file():
        raise FetchError(f"Expected regular file: {path}")
    h = hashlib.sha256()
    total = 0
    with path.open("rb") as fh:
        while True:
            chunk = fh.read(CHUNK_BYTES)
            if not chunk:
                break
            h.update(chunk)
            total += len(chunk)
    return h.hexdigest(), total


def verify_local_db(dest: Path) -> dict[str, object]:
    digest, n_bytes = _sha256_and_size(dest)
    if n_bytes != OKR_KHIPU_DB_BYTES:
        raise FetchError(f"Size mismatch: got {n_bytes}, expected {OKR_KHIPU_DB_BYTES}")
    if not hmac.compare_digest(digest, OKR_KHIPU_DB_SHA256):
        raise FetchError(f"SHA-256 mismatch: got {digest}, expected {OKR_KHIPU_DB_SHA256}")
    return {
        "status": "VERIFIED",
        "path": dest.name,
        "bytes": n_bytes,
        "sha256": digest,
        "commit": OKR_COMMIT_SHA,
    }


def fetch_khipu_db(dest: Path, *, timeout_s: int = 120) -> dict[str, object]:
    if dest.exists():
        if dest.is_symlink():
            raise FetchError(f"Refusing symlink destination: {dest}")
        return verify_local_db(dest)

    dest.parent.mkdir(parents=True, exist_ok=True)
    req = urllib.request.Request(
        OKR_RAW_URL,
        headers={"User-Agent": "cave-expedition-s142-fetch/1.0"},
    )
    fd, tmp_name = tempfile.mkstemp(prefix=".khipu_db_", dir=str(dest.parent))
    tmp_path = Path(tmp_name)
    try:
        h = hashlib.sha256()
        total = 0
        with os.fdopen(fd, "wb") as out_fh, urllib.request.urlopen(req, timeout=timeout_s) as resp:
            while True:
                chunk = resp.read(CHUNK_BYTES)
                if not chunk:
                    break
                total += len(chunk)
                if total > OKR_KHIPU_DB_BYTES:
                    raise FetchError(f"Download exceeded pinned size {OKR_KHIPU_DB_BYTES} B")
                out_fh.write(chunk)
                h.update(chunk)
        digest = h.hexdigest()
        if total != OKR_KHIPU_DB_BYTES:
            raise FetchError(f"Truncated download: {total} != {OKR_KHIPU_DB_BYTES}")
        if not hmac.compare_digest(digest, OKR_KHIPU_DB_SHA256):
            raise FetchError(f"SHA-256 mismatch: {digest} != {OKR_KHIPU_DB_SHA256}")
        os.chmod(tmp_path, 0o644)
        os.replace(tmp_path, dest)
    except Exception:
        if tmp_path.exists():
            tmp_path.unlink()
        raise
    return {
        "status": "DOWNLOADED_AND_VERIFIED",
        "path": dest.name,
        "bytes": OKR_KHIPU_DB_BYTES,
        "sha256": OKR_KHIPU_DB_SHA256,
        "commit": OKR_COMMIT_SHA,
    }


def main(argv: Optional[Sequence[str]] = None) -> int:
    ap = argparse.ArgumentParser(description="Fetch or verify SHA-256-pinned OKR khipu.db.")
    ap.add_argument(
        "--dest",
        type=Path,
        default=Path(__file__).resolve().parent / "data" / "khipu.db",
        help="Destination path for khipu.db (default: data/khipu.db).",
    )
    ap.add_argument("--check-only", action="store_true", help="Verify existing file without downloading.")
    ap.add_argument("--print-manifest", action="store_true", help="Print pinned provenance JSON offline.")
    ns = ap.parse_args(argv)

    try:
        if ns.print_manifest:
            out = {
                "commit": OKR_COMMIT_SHA,
                "url": OKR_RAW_URL,
                "bytes": OKR_KHIPU_DB_BYTES,
                "sha256": OKR_KHIPU_DB_SHA256,
                "license": "MIT",
            }
        elif ns.check_only:
            out = verify_local_db(ns.dest)
        else:
            out = fetch_khipu_db(ns.dest)
        sys.stdout.write(json.dumps(out, sort_keys=True) + "\n")
        return 0
    except (FetchError, OSError) as exc:
        sys.stderr.write(f"FAIL: {exc}\n")
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
