"""Lists translations whose English quote changed or was removed. Usage: python check.py ../Commentaries-Database"""
import hashlib
import sys
import tomllib
from pathlib import Path


def quote_hash(quote):
    return hashlib.sha256(quote.strip().encode("utf-8")).hexdigest()[:16]


def blocks(path, key):
    return tomllib.loads(path.read_text(encoding="utf-8")).get(key, []) if path.exists() else []


def main(english_root):
    here = Path(__file__).resolve().parent
    total = outdated = 0
    for file in sorted(here.glob("*/*.toml")):
        relative = file.relative_to(here)
        english = {(b.get("source_url", ""), quote_hash(b["quote"])) for b in blocks(Path(english_root) / relative, "commentary")}
        for block in blocks(file, "translation"):
            total += 1
            if (block["source_url"], block["quote_hash"]) not in english:
                outdated += 1
                print(f"OUTDATED {relative.as_posix()} {block['quote_hash']}")
    print(f"{total} translations, {outdated} outdated")
    return 1 if outdated else 0


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    sys.exit(main(sys.argv[1]))
