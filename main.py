"""Builder for the Best One Line of Python entry.

Writes a single line of Python (a flat-list-to-dict one-liner over a
realistic record) into output/entry.txt, with no trailing newline.
After writing, it reads the file back and refuses to finish silently
if the stored text differs from the intended one-liner.
"""

import os

ONE_LINER = "print(dict(zip(it:=iter(['name', 'Budi', 'age', 30, 'city', 'Jakarta']), it)))"

def _output_dir():
    for name in ("MAKEFUN_OUTPUT_DIR", "OUTPUT_DIR", "MAKEFUN_OUT_DIR"):
        value = os.environ.get(name)
        if value:
            return value
    return os.path.join(os.getcwd(), "output")

def main():
    out_dir = _output_dir()
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(ONE_LINER)
    with open(path, "r", encoding="utf-8", newline="") as handle:
        stored = handle.read()
    if stored != ONE_LINER:
        raise SystemExit("entry.txt does not match the intended one-liner")

if __name__ == "__main__":
    main()
