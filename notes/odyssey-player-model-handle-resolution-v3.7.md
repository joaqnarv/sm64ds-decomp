# Odyssey DS — player model handle resolution (V3.7)

## Purpose

Continue the V3.6 live-body-model investigation without guessing that a ModelFile ID is a NitroFS FAT index or assigning a character name to a model slot before the ROM mapping is resolved.

## Verified source facts

In `src/game/player/d_a_ply_methods.cpp`, the player setup loop creates four live body models:
- `mModels.mBodyModels[i]` loads `data_ov002_0210a68c[i]` as a `dExtSimpleModel_c`.
- The corresponding initial animation is loaded from `data_ov002_020ff480[i + 0xC4]`.
- The loop runs for `i = 0..3`.

The same translation unit defines these model handles:

| Handle variable | File ID / symbolic ID |
|---|---:|
| `data_ov002_0210ebb8` | `0x8080` |
| `data_ov002_0210e690` | `0x8081` |
| `data_ov002_0210ec38` | `0x8082` |
| `data_ov002_0210ec50` | `0x8083` |
| `data_ov002_0210ec60` | `0x80ba` |
| `data_ov002_0210e818` | `0x80c4` |

Other named handles include `ASSET_B_MARIO_ALL_BMD`, `ASSET_B_MARIO_BODY_BMD`, `ASSET_B_MARIO_HEAD_CAP_BMD`, and `ASSET_WARIO_METAL_MODEL_BMD`. The live-body setup uses the four-element `data_ov002_0210a68c` table, so the separately named Mario model handles must not automatically be treated as the live body model.

## Important ID distinction

`include/SharedFilePtr.h` documents that `SharedFilePtr` stores a 16-bit file ID. `include/private/arm9_archive_table.h` documents that IDs from `0x8000` upward refer to files in mounted NARC archives; IDs below `0x8000` are plain NitroFS FAT IDs.

Therefore `0x8080`–`0x8083` are archive file IDs, **not** NitroFS file indices. Looking them up directly in the NitroFS FNT/FAT list is invalid.

The repository's `tools/asset_catalog.py` documents the correct mapping path: parse NitroFS assets, decompress overlay 0, then read the game's overlay-0 asset-handle table at RAM address `0x020BD4B8` (count `0x80A`) to map handle IDs to file paths. Only after this mapping should the relevant BMDs be extracted, decompressed, and inspected for skeleton structure.

## What remains unresolved

- Exact NARC path and inner file path for each live-body handle in `data_ov002_0210a68c[0..3]`.
- Which of those four slots is Mario, based on the character-selection mapping rather than an assumed slot order.
- Bone counts, hierarchy, bind pose, and compatibility of the corresponding live-body BMDs with the player BCA corpus.
- The matching initial BCA for each live-body slot and its track-to-bone mapping.

## Next implementation gate

Do not author or install a replacement Roll BCA yet. First resolve the four live-body handles through overlay 0's asset-handle table, inspect their BMD skeletons, and identify the Mario slot. Then choose an existing 16-track BCA only if its tracks match that skeleton; otherwise build a retargeting map. This avoids producing animation data that compiles but deforms the wrong model or writes to unrelated bones.

## Validation status

This is a source-level and format-level investigation note. It does not claim a DS build, overlay link, ROM patch, emulator run, or a newly integrated animation.
