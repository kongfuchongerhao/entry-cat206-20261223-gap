"""make.fun entry #206: the cat clearly did not knock over that mug.

The picture (a calm orange tabby beside a freshly tipped coffee mug,
wearing its most innocent face) ships inside this repo as a single
base64 line in entry_data.b64 so the entry is fully self-contained:
no network, no third-party packages, just the standard library.
Running this file decodes that payload and writes it, byte for byte,
to $MAKEFUN_OUTPUT_DIR/entry.png (default /output/entry.png), which
is where the competition harness looks for the judged image.
"""

import base64
import os
import struct
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
PAYLOAD = HERE / "entry_data.b64"
MAX_BYTES = 1_048_576  # scorer cap: at most 1 MiB
EXPECT_W = EXPECT_H = 1024


def jpeg_size(data: bytes) -> tuple[int, int]:
    """Walk JPEG segments to the SOF marker and read (width, height)."""
    pos = 2  # skip SOI
    while pos + 4 <= len(data):
        if data[pos] != 0xFF:
            raise ValueError(f"bad segment marker at {pos}")
        marker = data[pos + 1]
        seg_len = struct.unpack(">H", data[pos + 2 : pos + 4])[0]
        if marker in (0xC0, 0xC1, 0xC2):  # SOF0/1/2 carry the frame size
            height, width = struct.unpack(">HH", data[pos + 5 : pos + 9])
            return width, height
        pos += 2 + seg_len
    raise ValueError("no SOF segment found")


def check(data: bytes) -> None:
    """Guard the decoded bytes before anything reaches the output dir."""
    if not (data.startswith(b"\xff\xd8") and data.endswith(b"\xff\xd9")):
        raise ValueError("payload is not a whole JPEG (SOI/EOI missing)")
    if len(data) > MAX_BYTES:
        raise ValueError(f"payload {len(data)}B exceeds {MAX_BYTES}B cap")
    width, height = jpeg_size(data)
    if (width, height) != (EXPECT_W, EXPECT_H):
        raise ValueError(f"payload is {width}x{height}, want {EXPECT_W}x{EXPECT_H}")


def main() -> int:
    raw = PAYLOAD.read_text(encoding="ascii").strip()
    if not raw or any(c.isspace() for c in raw):
        raise ValueError("entry_data.b64 must be one non-empty base64 line")
    try:
        data = base64.b64decode(raw, validate=True)
    except ValueError as exc:
        raise ValueError(f"entry_data.b64 is not valid base64: {exc}") from exc
    check(data)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    dest = out_dir / "entry.png"
    tmp = dest.with_suffix(".png.tmp")
    tmp.write_bytes(data)
    tmp.replace(dest)  # atomic: the harness never sees a partial file
    print(f"[{len(data)} bytes -> {dest}]", file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
