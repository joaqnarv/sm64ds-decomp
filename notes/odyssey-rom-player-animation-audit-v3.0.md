# Odyssey DS — ROM player-animation asset audit V3.0

## Source inspected
- User-provided archive: `Super Mario 64 DS (Europe) (EnFrDeEsIt).zip`
- Inner ROM: `Super Mario 64 DS (Europe) (En,Fr,De,Es,It).nds`
- ROM size: 16,777,216 bytes
- SHA-256: `ce5829aaa79f06c67140ed1f45cbca738b0a9d0180538c8c1498472d859db032`
- NitroFS file entries parsed: 2,072

## Confirmed player assets
The NitroFS inventory contains:
- `data/player/b_mario_all.bmd` — 11,106 bytes, file ID 784, ROM offset `0x684b18`
- `data/player/b_mario_body.bmd` — 5,817 bytes, file ID 785, ROM offset `0x68561c`
- `data/player/b_mario_head_cap.bmd` — 5,543 bytes, file ID 786, ROM offset `0x686cb8`
- `data/player/` contains 154 files with the `.bca` extension and 4 `.bmd` files total.

Representative player animation resources found:
- `su_wait.bca`, `su_walk.bca`, `su_run.bca`
- `su_walk_start.bca`, `su_walk_end.bca`, `su_jump.bca`, `su_jump_end.bca`
- `fall_die.bca`, `shoot.bca`, `shoot_to_fly.bca`
- `swim.bca`, `swim_wait.bca`, `swim_attack.bca`
- `h_carry_start.bca`, `h_carry_throw.bca`, `h_carry_wait.bca`
- `p_koopa_hold.bca`, `p_koopa_throw.bca`
- `puton_t_cap.bca`

These filenames and counts are directly confirmed by parsing the ROM NitroFS directory/FAT. They do not, by themselves, prove animation semantics, skeleton compatibility between every clip, or the runtime state binding.

## Compression / parsing status
The inspected BMD/BCA files begin with the four-byte marker `LZ77`. Their stored bytes are therefore not yet the decoded BMD/BCA payload. The project header `include/BCA_File.h` documents the in-memory BCA sampling layout, but does not implement this ROM file's outer decompression/container step.

Before authoring a new BCA:
1. Identify and validate the `LZ77` wrapper used by this ROM.
2. Decode `b_mario_all.bmd` and inspect its actual skeleton/bone count and hierarchy.
3. Decode a small representative set of player BCAs and compare their track counts against the Mario skeleton.
4. Inspect current runtime animation IDs/state bindings.
5. Only then create a new Roll clip with verified bone indices and run structural validation.

## Animation production decision
Roll remains the first custom animation target, but no fabricated BCA is committed in this audit. The desired motion brief is:
- readable compact silhouette at DS resolution;
- anticipation: lower center of mass and tuck arms/legs;
- action: curled body with controlled forward rotation, keeping the head/cap silhouette readable;
- recovery: unwind with follow-through and return to a stable locomotion pose;
- no animation-driven root displacement that conflicts with physics;
- clean interruption and blend back to locomotion.

The Ryv's Lab videos remain visual direction references. New motion must be authored as an original clip compatible with the verified SM64DS skeleton; this audit does not copy or redistribute ROM assets.

## Honest status
- ROM opened and NitroFS/FAT parsed successfully.
- Mario BMD filenames and 154 player BCA entries confirmed.
- No ROM asset was modified or redistributed.
- No BCA was authored yet because the ROM's `LZ77` container and decoded skeleton have not yet been validated.
- No ARM9 build, ROM patch, emulator, or Nintendo DS test was performed.
