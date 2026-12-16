# Odyssey DS V3.2 — decoded Mario model / animation rig audit

## ROM evidence

The LZ77/LZ10 decoder was applied to the supplied European ROM's player resources.
The three Mario BMDs all report one bone in the decoded BMD header:

| Resource | Decoded bytes | BMD numBones |
|---|---:|---:|
| `data/player/b_mario_all.bmd` | 19,460 | 1 |
| `data/player/b_mario_body.bmd` | 9,648 | 1 |
| `data/player/b_mario_head_cap.bmd` | 9,980 | 1 |
| `data/player/wario_metal_model.bmd` | 14,408 | 16 |

Animation files report a different apparent rig size. For example,
`data/player/su_run.bca` decodes to 2,080 bytes and has:

- `numFrames = 30`
- `looping = 1`
- `scaleValues = 0x18`
- `rotationValues = 0x1c`
- `translationValues = 0x4e4`
- `boneTracks = 0x5e0`

The track table occupies the final 0x240 bytes, exactly 16 records of 0x24
bytes each. Thus this BCA contains 16 bone-track records, while the three
Mario BMD headers each report one bone. The Wario metal BMD reports 16 bones.

## Runtime source cross-check

The current branch's `daPly_c::SetAnim` chooses a body model using
`GetBodyModelID(character & 0xff, 0)` and passes the selected BCA to that
model's `SetAnim`. `ModelComponents::UpdateBones` starts its bone walk at
`modelFile->bones`; the walk selects an animation track using the node's
bone index. These facts mean the actual runtime model/BCA pairing must be
resolved before generating new BCA clips.

## Decision / blocker

Do **not** author or bind new Mario BCA clips yet. The one-bone Mario BMD
headers versus 16-track player BCAs are a genuine mismatch that needs
resolution, not something to paper over by assuming a 16-bone Mario skeleton.
Possible explanations include model variants, character-specific model
selection, or a separate animation skeleton; none is established by the
current evidence.

Next investigation:
1. Trace `GetBodyModelID` and the model file table for Mario.
2. Identify the actual BMD used by Mario in the normal player configuration.
3. Inspect its bone table and compare bone indices with `su_wait`, `su_walk`,
   `su_run`, and `su_jump`.
4. Only then map the animation tracks and replace the provisional Roll clip.

No retail asset bytes are committed. No ROM was modified. No game build or
emulator test was performed.
