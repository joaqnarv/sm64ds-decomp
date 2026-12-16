#!/usr/bin/env python3
"""Inspect decoded SM64DS BMD0 models and BCA0 animation resources.

Input files must already have their outer LZ77/LZ10 wrapper decoded.
This tool is read-only and never edits a ROM.
"""
from __future__ import annotations

import argparse
import json
import struct
from pathlib import Path


class ResourceFormatError(ValueError):
    pass


def _u32(data: bytes, offset: int) -> int:
    if offset < 0 or offset + 4 > len(data):
        raise ResourceFormatError(f"u32 at 0x{offset:x} is outside the file")
    return struct.unpack_from("<I", data, offset)[0]


def inspect_bmd(data: bytes) -> dict:
    """Read the BMD_File header and its 0x40-byte bone table."""
    if len(data) < 0x38:
        raise ResourceFormatError("BMD header is truncated")
    num_bones = _u32(data, 0x04)
    bones_offset = _u32(data, 0x08)
    num_groups = _u32(data, 0x0c)
    groups_offset = _u32(data, 0x10)
    if num_bones and (bones_offset < 0x38 or bones_offset + num_bones * 0x40 > len(data)):
        raise ResourceFormatError("BMD bone table exceeds file bounds")
    if num_groups and (groups_offset < 0x38 or groups_offset + num_groups * 8 > len(data)):
        raise ResourceFormatError("BMD display-list group table exceeds file bounds")
    bones = []
    for index in range(num_bones):
        base = bones_offset + index * 0x40
        trans = struct.unpack_from("<iii", data, base + 0x24)
        num_materials = struct.unpack_from("<H", data, base + 0x30)[0]
        bones.append({
            "index": index,
            "rest_translation": list(trans),
            "material_count": num_materials,
            "record_offset": base,
        })
    return {
        "kind": "BMD0",
        "bytes": len(data),
        "scale_shift": data[0],
        "num_bones": num_bones,
        "bones_offset": bones_offset,
        "num_display_list_groups": num_groups,
        "display_list_groups_offset": groups_offset,
        "bones": bones,
    }


def inspect_bca(data: bytes) -> dict:
    """Read BCA header and the complete 0x24-byte track table."""
    if len(data) < 0x18:
        raise ResourceFormatError("BCA header is truncated")
    frames = struct.unpack_from("<H", data, 0x02)[0]
    looping = data[0x04]
    scale_offset, rotation_offset, translation_offset, tracks_offset = struct.unpack_from(
        "<IIII", data, 0x08
    )
    offsets = [scale_offset, rotation_offset, translation_offset, tracks_offset]
    if any(offset < 0x18 or offset > len(data) for offset in offsets):
        raise ResourceFormatError("BCA data pointer is outside the file")
    if not (scale_offset <= rotation_offset <= translation_offset <= tracks_offset):
        raise ResourceFormatError("BCA value arrays are not in expected order")
    table_bytes = len(data) - tracks_offset
    if table_bytes == 0 or table_bytes % 0x24:
        raise ResourceFormatError("BCA track table is empty or not a multiple of 0x24")
    track_count = table_bytes // 0x24
    tracks = []
    for track_index in range(track_count):
        base = tracks_offset + track_index * 0x24
        channels = []
        for channel_index in range(9):
            shift, animated, value_index = struct.unpack_from("<BBH", data, base + channel_index * 4)
            channels.append({
                "channel": channel_index,
                "shift": shift,
                "animated": bool(animated),
                "value_index": value_index,
            })
        tracks.append({
            "index": track_index,
            "animated_channel_count": sum(c["animated"] for c in channels),
            "channels": channels,
        })
    return {
        "kind": "BCA0",
        "bytes": len(data),
        "num_frames": frames,
        "looping": bool(looping),
        "scale_values_offset": scale_offset,
        "rotation_values_offset": rotation_offset,
        "translation_values_offset": translation_offset,
        "bone_tracks_offset": tracks_offset,
        "track_count_from_file_tail": track_count,
        "tracks": tracks,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("kind", choices=("bmd", "bca"))
    parser.add_argument("input", type=Path)
    parser.add_argument("--compact", action="store_true")
    args = parser.parse_args()
    raw = args.input.read_bytes()
    result = inspect_bmd(raw) if args.kind == "bmd" else inspect_bca(raw)
    print(json.dumps(result, indent=None if args.compact else 2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
