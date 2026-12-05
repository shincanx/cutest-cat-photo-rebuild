"""Mochi's First Butterfly — Cutest Cat Photo Contest entry.

Reads the pre-rendered picture (entry.png.b64, one line of base64 text
shipped beside this file) and writes the decoded PNG to the output
directory as entry.png. Standard library only; no network, no fonts,
no image libraries — the picture is produced by decoding, not drawing.
"""
import base64
import os
from pathlib import Path


def main():
    here = Path(__file__).resolve().parent
    encoded = "".join(
        (here / "entry.png.b64").read_text(encoding="ascii").split()
    )
    picture = base64.b64decode(encoded, validate=True)
    if not picture.startswith(b"\x89PNG\r\n\x1a\n"):
        raise ValueError("decoded bytes are not a PNG image")
    os.environ.setdefault("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(os.environ["MAKEFUN_OUTPUT_DIR"], exist_ok=True)
    target = os.path.join(os.environ["MAKEFUN_OUTPUT_DIR"], "entry.png")
    with open(target, "wb") as f:
        f.write(picture)
    print(f"wrote {target} ({len(picture)} bytes)")


if __name__ == "__main__":
    main()
