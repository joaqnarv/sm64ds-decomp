#!/usr/bin/env python3
"""Decode SM64DS resource files with the four-byte LZ77 wrapper + Nitro LZ10.

The ROM's player BMD/BCA resources begin with ASCII "LZ77", followed by a
standard 0x10 LZ10 stream header (one type byte and a 24-bit little-endian
uncompressed size). This tool only decodes the resource payload; it does not
extract files from a ROM or modify a ROM.
"""
from __future__ import annotations

import argparse
from pathlib import Path


class LZ77DecodeError(ValueError):
    """Raised when an SM64DS LZ77 resource is malformed."""


def decompress_lz10(payload: bytes, *, max_output: int = 64 * 1024 * 1024) -> bytes:
    """Decode a Nintendo DS LZ10 stream whose header starts at payload[0]."""
    if len(payload) < 4:
        raise LZ77DecodeError("LZ10 header is truncated")
    if payload[0] != 0x10:
        raise LZ77DecodeError(f"unsupported compression type 0x{payload[0]:02x}")
    expected = int.from_bytes(payload[1:4], "little")
    if expected > max_output:
        raise LZ77DecodeError(
            f"declared output {expected} exceeds safety limit {max_output}"
        )

    out = bytearray()
    pos = 4
    while len(out) < expected:
        if pos >= len(payload):
            raise LZ77DecodeError("missing LZ10 flag byte")
        flags = payload[pos]
        pos += 1
        for bit in range(7, -1, -1):
            if len(out) >= expected:
                break
            if flags & (1 << bit):
                if pos + 2 > len(payload):
                    raise LZ77DecodeError("truncated LZ10 back-reference")
                first, second = payload[pos], payload[pos + 1]
                pos += 2
                count = (first >> 4) + 3
                distance = (((first & 0x0F) << 8) | second) + 1
                if distance > len(out):
                    raise LZ77DecodeError(
                        f"back-reference distance {distance} exceeds output {len(out)}"
                    )
                for _ in range(count):
                    if len(out) >= expected:
                        break
                    out.append(out[-distance])
            else:
                if pos >= len(payload):
                    raise LZ77DecodeError("truncated LZ10 literal")
                out.append(payload[pos])
                pos += 1

    return bytes(out)


def decompress_sm64ds_resource(data: bytes, *, max_output: int = 64 * 1024 * 1024) -> bytes:
    """Decode an SM64DS file beginning with b'LZ77' and a standard LZ10 body."""
    if len(data) < 8 or data[:4] != b"LZ77":
        raise LZ77DecodeError('expected four-byte "LZ77" resource prefix')
    return decompress_lz10(data[4:], max_output=max_output)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path, help="compressed SM64DS .bmd/.bca resource")
    parser.add_argument("output", type=Path, help="destination for decoded resource")
    parser.add_argument("--max-output", type=int, default=64 * 1024 * 1024)
    args = parser.parse_args()

    decoded = decompress_sm64ds_resource(
        args.input.read_bytes(), max_output=args.max_output
    )
    args.output.write_bytes(decoded)
    print(f"decoded {args.input} -> {args.output} ({len(decoded)} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
