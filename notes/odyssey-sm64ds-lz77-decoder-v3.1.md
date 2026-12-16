# Odyssey DS V3.1 — SM64DS LZ77 resource decoder

## Finding

The supplied European SM64DS ROM contains player BMD/BCA resources with this
on-disk prefix:

- bytes 0–3: ASCII `LZ77`
- byte 4: `0x10`, the Nintendo DS LZ10 compression type
- bytes 5–7: 24-bit little-endian uncompressed size
- byte 8 onward: LZ10 flag/literal/back-reference stream

This was verified against the actual ROM resources, not inferred from the file
extension. Examples:

| Resource | Compressed file bytes | Decoded bytes | Decoded signature |
|---|---:|---:|---|
| `data/player/b_mario_all.bmd` | 11,106 | 19,460 | `01 00 00 00 01 00 00 00...` |
| `data/player/su_run.bca` | 1,733 | 2,080 | `10 00 1e 00 01 00 00 00...` |
| `data/player/su_wait.bca` | 3,016 | 3,512 | `10 00 78 00 01 00 00 00...` |

The decoded lengths exactly match the three-byte size field. The compressed
streams are consumed without truncation. The game's source also contains the
SDK LZ16 decoder and BIOS LZ8/LZ16 decompression stubs; the resource samples
above specifically identify the LZ10 variant used by these player files.

## Implementation

- `tools/odyssey_lz77.py`: standalone, read-only decoder for extracted
  `.bmd`/`.bca` resources. It validates the wrapper, LZ10 header, declared
  output cap, literals, and back-references.
- `tools/test_odyssey_lz77.py`: synthetic unit tests for literals, overlapping
  back-references, the SM64DS wrapper, and malformed input.

Example:

```sh
python tools/odyssey_lz77.py b_mario_all.bmd.lz77 b_mario_all.bmd
python -m unittest discover -s tools -p 'test_odyssey_lz77.py'
```

## Scope and limitations

This milestone only decodes the compression wrapper. It does not extract
NitroFS files, rewrite the ROM, or establish the Mario skeleton's bone names or
indices. Next, decode all four player BMDs and the relevant BCAs, parse their
headers/track tables, and cross-check bone counts and channel bounds before
authoring any new animation. No retail assets are committed to this repository.
