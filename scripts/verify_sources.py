
import hashlib
import json
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[1]
MANIFEST_PATH = BASE_DIR / "docs" / "source_manifest.json"


def calculate_sha256(path):
    digest = hashlib.sha256()

    with path.open("rb") as file:
        for chunk in iter(lambda: file.read(1024 * 1024), b""):
            digest.update(chunk)

    return digest.hexdigest()


def main():
    print("=" * 60)
    print("UC2 - SOURCE INTEGRITY VERIFICATION")
    print("=" * 60)

    with MANIFEST_PATH.open(encoding="utf-8-sig") as file:
        manifest = json.load(file)

    sources = manifest["sources"]
    passed = 0

    for source in sources:
        path = BASE_DIR / source["file_path"]

        print(f"\nSource: {source['publisher']}")
        print(f"File: {path.name}")

        if not path.is_file():
            print("FAIL - Source file missing")
            continue

        actual_size = path.stat().st_size
        actual_hash = calculate_sha256(path)

        size_match = actual_size == source["size_bytes"]
        hash_match = actual_hash == source["sha256"]

        print(f"Expected size: {source['size_bytes']}")
        print(f"Actual size:   {actual_size}")
        print(f"Expected SHA-256: {source['sha256']}")
        print(f"Actual SHA-256:   {actual_hash}")

        print("File size:", "PASS" if size_match else "FAIL")
        print("SHA-256:", "PASS" if hash_match else "FAIL")

        if size_match and hash_match:
            passed += 1
            print("Source integrity: PASSED")
        else:
            print("Source integrity: FAILED")

    print("\n" + "=" * 60)
    print(f"Sources verified: {passed}/{len(sources)}")

    if sources and passed == len(sources):
        print("FINAL SOURCE INTEGRITY CHECK: PASSED")
        return 0

    print("FINAL SOURCE INTEGRITY CHECK: FAILED")
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
