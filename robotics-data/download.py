"""Re-download exact public artifacts used in preliminary checks (no video).
Run from anywhere. Only nad and nist are downloaded; larger candidate datasets
remain external links in README.md. Existing mismatched files are NOT overwritten.
"""
import argparse
import hashlib
import json
from pathlib import Path
import tempfile
from urllib.request import Request, urlopen

HERE = Path(__file__).resolve().parent
def check(path, record):
    if not path.is_file() or path.stat().st_size != record["bytes"]:
        return False
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest() == record["sha256"]

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--dataset", choices=["nad", "nist", "all"], default="all")
    parser.add_argument("--root", type=Path, default=HERE,
                        help="Directory holding nad/ and nist/")
    parser.add_argument("--verify-only", action="store_true")
    args = parser.parse_args()
    records = json.loads((HERE / "manifest.json").read_text())
    for record in records:
        if args.dataset not in ("all", record["group"]):
            continue
        dest = args.root / record["path"]
        if check(dest, record):
            print("verified", record["path"])
            continue
        if args.verify_only or dest.exists():
            raise SystemExit(f"Missing/mismatched file: {dest}; no overwrite.")
        dest.parent.mkdir(parents=True, exist_ok=True)
        # Close the temporary file before renaming it (also works on Windows).
        with tempfile.NamedTemporaryFile(dir=dest.parent, delete=False) as tmp:
            name = Path(tmp.name)
        try:
            request = Request(record["url"], headers={"User-Agent": "research-reproducibility/1.0"})
            with urlopen(request, timeout=120) as response, name.open("wb") as tmp:
                for chunk in iter(lambda: response.read(1024*1024), b""):
                    tmp.write(chunk)
                    if tmp.tell() > record["bytes"]:
                        raise RuntimeError(f"Upstream file larger than recorded: {record['url']}")
            if not check(name, record):
                raise RuntimeError(f"Upstream contents differ: {record['url']}")
            name.replace(dest)
            print("downloaded and verified", record["path"])
        finally:
            name.unlink(missing_ok=True)

if __name__ == "__main__":
    main()
