"""Record or verify the size and SHA-256 of selected files in a Fluent handoff."""

import argparse
import hashlib
import json
import os
import sys
from pathlib import Path


MANIFEST = "manifest.json"


def bundle_file(root, name):
    if not isinstance(name, str) or not name:
        raise ValueError(f"Expected a relative file path: {name!r}")
    if Path(name).anchor or ".." in Path(name).parts:
        raise ValueError(f"Expected a relative file path: {name!r}")
    path = root / name
    resolved = path.resolve()
    if not resolved.is_relative_to(root) or resolved == root / MANIFEST:
        raise ValueError(f"Invalid bundle path: {name}")
    if not path.is_file():
        raise ValueError(f"Missing file: {name}")
    return path


def fingerprint(path):
    before = path.stat()
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(block)
    after = path.stat()
    if (
        not os.path.samestat(before, after)
        or before.st_size != after.st_size
        or before.st_mtime_ns != after.st_mtime_ns
    ):
        raise ValueError(f"File changed during hashing: {path.name}")
    return {"bytes": after.st_size, "sha256": digest.hexdigest()}


def create(root, names):
    target = root / MANIFEST
    if target.exists():
        raise ValueError(f"{MANIFEST} already exists. Use a new bundle directory.")
    files = {}
    for name in names:
        path = bundle_file(root, name)
        key = path.relative_to(root).as_posix()
        if key in files:
            raise ValueError(f"Duplicate path: {key}")
        files[key] = fingerprint(path)
    content = json.dumps({"files": files}, indent=2, ensure_ascii=False)
    stream = target.open("x", encoding="utf-8")
    try:
        with stream:
            stream.write(content + "\n")
    except OSError:
        target.unlink(missing_ok=True)
        raise
    print(f"Recorded {len(files)} files in {MANIFEST}")


def verify(root):
    manifest = json.loads((root / MANIFEST).read_text(encoding="utf-8"))
    files = manifest.get("files") if isinstance(manifest, dict) else None
    if not isinstance(files, dict) or not files:
        raise ValueError("Expected a nonempty files mapping")
    errors = []
    for name, expected in files.items():
        try:
            actual = fingerprint(bundle_file(root, name))
            if actual != expected:
                errors.append(f"Size or SHA-256 mismatch: {name}")
        except (OSError, ValueError) as error:
            errors.append(str(error))
    if errors:
        raise ValueError("\n".join(errors))
    print(f"Verified {len(files)} listed files")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path.cwd(), help="Bundle directory")
    commands = parser.add_subparsers(dest="command", required=True)
    commands.add_parser("create").add_argument("files", nargs="+", help="Paths relative to root")
    commands.add_parser("verify")
    args = parser.parse_args()
    try:
        root = args.root.resolve(strict=True)
        if args.command == "create":
            create(root, args.files)
        else:
            verify(root)
    except (OSError, ValueError) as error:
        print(error, file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
