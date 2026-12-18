#!/usr/bin/env python3
"""Robot Baking Bread — make.fun one-image entry.

Validates the bundled entry.png (a tiny flour-dusted kitchen robot proudly
holding a hilariously lopsided sourdough loaf) and copies it to the output
location the grader reads: $OUTPUT_DIR/entry.png, defaulting to
/output/entry.png. Standard library only; no Pillow needed.
"""

import os
import struct
import sys

PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
EXPECTED_WIDTH = 1024
EXPECTED_HEIGHT = 1024
MAX_BYTES = 1024 * 1024  # 1 MiB gate limit


def validate_png(data: bytes) -> tuple[int, int]:
    """Check PNG signature and IHDR dimensions; return (width, height)."""
    if len(data) > MAX_BYTES:
        raise ValueError(f"entry.png is {len(data)} bytes, over the 1 MiB limit")
    if not data.startswith(PNG_SIGNATURE):
        raise ValueError("entry.png does not start with the PNG signature")
    if len(data) < 33 or data[12:16] != b"IHDR":
        raise ValueError("entry.png is truncated or missing its IHDR chunk")
    width, height = struct.unpack(">II", data[16:24])
    if (width, height) != (EXPECTED_WIDTH, EXPECTED_HEIGHT):
        raise ValueError(
            f"entry.png is {width}x{height}, expected "
            f"{EXPECTED_WIDTH}x{EXPECTED_HEIGHT}"
        )
    # The gate wants a whole PNG, so also require the closing IEND chunk;
    # a truncated copy would otherwise pass the header checks above.
    if not data.endswith(b"IEND\xaeB`\x82"):
        raise ValueError("entry.png has no IEND trailer; the file is truncated")
    return width, height


def main() -> int:
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.png")
    if not os.path.isfile(source):
        raise FileNotFoundError(
            f"bundled image missing: expected entry.png beside main.py at {source}"
        )
    with open(source, "rb") as fh:
        data = fh.read()
    width, height = validate_png(data)

    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    dest = os.path.join(output_dir, "entry.png")
    with open(dest, "wb") as fh:
        fh.write(data)

    with open(dest, "rb") as fh:
        written = fh.read()
    if written != data:
        raise ValueError("output entry.png does not match the bundled image")
    print(f"wrote {dest}: {width}x{height} PNG, {len(data)} bytes")
    return 0


if __name__ == "__main__":
    sys.exit(main())
