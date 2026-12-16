# Odyssey DS V3.3 — Mario model / BCA track-table investigation

## Corrected interpretation

The ROM was parsed again directly from the supplied Europe ROM. The BMD header
layout is corroborated by the repository's `include/BMD_File.h`: the bone
count is at offset `0x04`, and each bone record is `0x40` bytes.

| Player model | Decoded size | BMD bone count |
|---|---:|---:|
| `b_mario_all.bmd` | 19,460 | 1 |
| `b_mario_body.bmd` | 9,648 | 1 |
| `b_mario_head_cap.bmd` | 9,980 | 1 |
| `wario_metal_model.bmd` | 14,408 | 16 |

For `su_run.bca`, the BCA header points to a trailing table at `0x5e0`.
The decoded file ends at `0x820`, so the table contains exactly
`(0x820 - 0x5e0) / 0x24 = 16` track records. The clip has 30 frames and loops.
The same 16-record tail pattern is present in the sampled `su_wait` and
`su_jump` files.

## What this does and does not prove

It proves that the sampled Mario-named BMD files have one BMD bone each and
that these sampled BCA clips carry 16 bone-track records. It does **not**
prove that all 16 tracks are applied to Mario's visible geometry. The engine's
bone walker indexes the BCA table using the current BMD bone index; with a
one-bone BMD, that walk begins at track 0. The remaining BCA records may be
shared clip-bank data or intended for another model variant, but that is not
yet established.

The player class has five body-model slots (four ordinary slots plus a metal
Wario slot) and a separate group of head models. Its `SetAnim` path chooses
a body-model slot via `GetBodyModelID` and applies the BCA to that model.
The precise resource mapping in the model-construction routine is not yet
fully recovered, so no new clip should be bound yet.

## New inspection tool

- `tools/odyssey_anim_audit.py` reads decoded BMD headers/bone records and
  BCA headers/track records with bounds checks.
- `tools/test_odyssey_anim_audit.py` adds four synthetic tests for the
  BMD header, BCA tail-table count, and malformed offsets.

Run after decoding with the V3.1 decoder:

```sh
python tools/odyssey_lz77.py b_mario_all.bmd b_mario_all.decoded
python tools/odyssey_anim_audit.py bmd b_mario_all.decoded
python tools/odyssey_anim_audit.py bca su_run.decoded
python -m unittest discover -s tools -p 'test_odyssey_anim_audit.py'
```

No ROM bytes or extracted retail assets are committed. No ROM patch, game build,
or emulator test was performed. Next: recover the player model-construction
resource table and verify the exact model/BCA pairing before creating new clips.
