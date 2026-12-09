"""Small Refactor, 214 Files, One Line.

Writes one commit-message line to /output/entry.txt.
Deterministic: the same bytes on every run.
"""

import hashlib
import os

ENTRY = "refactor: deleted a function nobody used (it was used in 214 files)"
EXPECTED_SHA256 = "c3f3ba46abf89e6cb286478c23f550362129bc637800316701b9c24397546557"
EXPECTED_BYTES = 67
OUT_DIR = "/output"
OUT_PATH = os.path.join(OUT_DIR, "entry.txt")


def prepare_output_dir(path):
    """Empty the output dir's contents; never remove the dir itself."""
    os.makedirs(path, exist_ok=True)
    for name in os.listdir(path):
        full = os.path.join(path, name)
        if os.path.isdir(full) and not os.path.islink(full):
            for sub in os.listdir(full):
                os.remove(os.path.join(full, sub))
            os.rmdir(full)
def main():
    prepare_output_dir(OUT_DIR)
    data = ENTRY.encode("utf-8")
    if not 1 <= len(ENTRY) <= 140 or not ENTRY.strip():
        raise SystemExit("gate: entry must be 1-140 non-whitespace chars")
    if len(data) != EXPECTED_BYTES:
        raise SystemExit("byte count mismatch")
    with open(OUT_PATH, "wb") as f:
        f.write(data)
    with open(OUT_PATH, "rb") as f:
        back = f.read()
    if hashlib.sha256(back).hexdigest() != EXPECTED_SHA256:
        raise SystemExit("sha256 mismatch")
    print("wrote %s (%d bytes, sha256 %s)" % (OUT_PATH, len(back), EXPECTED_SHA256))


if __name__ == "__main__":
    main()

