# Odyssey DS V3.5 — resolved Mario body animation path

## Important correction to the earlier rig hypothesis

The player source and class layout resolve the apparent one-bone/16-track contradiction.

The live player does **not** animate `b_mario_all.bmd` directly as its primary body. The player owns a five-entry body-model array:

- `daPly_c::Models::mBodyModels[5]` at player offset `0x0dc`
- element type: `dExtAnm2Model_c`
- first four slots are character body models
- slot 4 is the metal-Wario model

The class layout and constructor analysis in `include/daPly_c.h` establish that
`func_ov002_020e5948` allocates these models as 0x78-byte
`dExtAnm2Model_c` objects. The separate `mAnmModel1` and `mAnmModel2`
are distinct animation-model objects and are not the four ordinary player
body slots.

## Runtime animation path is confirmed

`daPly_c::SetAnim` does the following:

1. Calculates `fileBase = animId << 2`.
2. Loads the selected character's animation resource from
   `data_ov002_020ff480[fileBase + (param1 & 3)]`.
3. Selects the live body object using
   `mModels.mBodyModels[GetBodyModelID(character & 0xff, 0)]`.
4. Calls that object's `SetAnim(BCA_File*, flags, speed, startFrame)`.

`GetBodyModelID` returns the selected character slot, except it returns
slot 4 when the player is metal. This confirms that the player BCA bank is
intended to animate the live body-model objects, rather than the separately
named combined/head resource guessed in the earlier note.

The model-construction routine also declares four ordinary body model file
handles and loads the body models into those four objects. Its source is
`daPly_c::func_ov002_020e5948` at overlay address `0x020e5948`.

## What is resolved, and what remains open

Resolved:
- The primary player animation object is `mBodyModels[character]`.
- The animation file is selected by animation ID and character slot.
- The ordinary body model is a 16-track-compatible animated model path.
- The one-bone `b_mario_all/body/head_cap` resources from the earlier ROM
  sample are not enough evidence to describe the live body rig.

Still to recover before generating BCA:
- Exact four body BMD file IDs / names in the constructor's handle table.
- The exact live model's bone names/order and rest transforms.
- Which BCA IDs correspond to idle, run, jump, roll and other movement states.
- Per-channel value ranges and key timing for a valid replacement clip.

## Production decision

Do not generate a replacement BCA until the four body BMD handles and
bone-index map have been verified from the actual model resource loaded by
`func_ov002_020e5948`. This avoids accidentally animating a head, combined
render model, or unrelated character asset.

No retail ROM assets were committed. No ROM was patched, built, or tested in
an emulator.
