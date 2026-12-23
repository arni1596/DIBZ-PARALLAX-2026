"""Validate the published scientific bundle against its release manifest."""
import hashlib
import json
from pathlib import Path, PurePosixPath

EXPECTED_ASSETS = 630


def verify_assets(root, manifest):
    records = manifest["files"]
    if len(records) != EXPECTED_ASSETS or manifest["notCleared"]:
        raise ValueError("Unexpected cleared asset inventory")
    root = root.resolve()
    seen = set()
    total = 0
    for record in records:
        key = record["path"]
        rel = PurePosixPath(key)
        path = (root / key).resolve()
        if (rel.is_absolute() or ".." in rel.parts or "\\" in key
                or not path.is_relative_to(root) or path in seen
                or record["distribution_decision"] != "CLEARED"):
            raise ValueError(f"Duplicate, unsafe or uncleared asset: {key}")
        seen.add(path)
        if not path.is_file():
            raise ValueError(f"Missing asset: {key}")
        with path.open("rb") as asset:
            digest = hashlib.file_digest(asset, "sha256").hexdigest()
        size = path.stat().st_size
        if size != record["bytes"] or digest != record["sha256"]:
            raise ValueError(f"Asset integrity mismatch: {key}")
        total += size
    return len(seen), total


def main():
    root = Path(__file__).resolve().parents[1]
    manifest = json.loads((root / "release/PARALLAX_CLEARED_ASSETS_MANIFEST.json").read_text(encoding="utf-8"))
    try:
        count, size = verify_assets(root, manifest)
    except (ValueError, KeyError, OSError) as error:
        raise SystemExit(str(error)) from error
    print(f"PASS: {count} cleared scientific assets, {size} bytes.")


if __name__ == "__main__":
    main()
