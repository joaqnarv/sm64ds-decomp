# Odyssey DS — Rmy/Ryv Reference Audit

Date checked: 2026-12-14  
Implementation branch: `odyssey/native-movement-v1`

## Reference identity and source material

The supplied channel handle `@rmy_xyz` is associated with the Super Mario Odyssey DS creator known as Ryv (previously RMY). The relevant public references identified are:

- [Ryv's Lab — "Yes, it's happening."](https://www.youtube.com/watch?v=bWwnMEiEel8), published 2026-09-11.
- [Ryv's Lab — Super Mario Odyssey DS - NFGD 2022 Trailer](https://www.youtube.com/watch?v=etuDiQDIEvo), published 2022-12-30.
- [Ryv — Where does Mario Odyssey DS really stand?](https://www.youtube.com/watch?v=JK5vxwPUg-0), published 2025-10-25.
- [Ryv's Lab — Cap Kingdom on DS - Preview](https://www.youtube.com/watch?v=HEPs9a3avME), published 2023-04-26.
- [Gaming Reinvented — interview with Ryv](https://gamingreinvented.com/interview/lets-interview-super-mario-odyssey-ds-dev-ryv/), published 2026-10-29.

This audit uses the accessible public video titles/descriptions and the written interview. It is not a frame-by-frame animation transcription of the videos; timings, exact button bindings, and animation clips must be visually checked against the videos before being treated as specifications.

## What the reference actually establishes

1. The project's stated target is a DS demake that mixes Odyssey with Super Mario 64 DS, rather than a one-to-one Switch port.
2. Ryv says the original custom work began by changing Mario's physics because movement changes what kinds of level geometry and mechanics are possible.
3. The creator's 2026 video description explicitly credits Skelux as the first to recreate Roll and Ground Pound Jump in SM64 DS, and says Ryv rewrote those mechanics with his own logic rather than borrowing that code. The description also notes that the recreation was still less smooth than the reference at that point.
4. The 2026 interview confirms a custom moveset and capture mechanics. It does not provide a complete authoritative list of every move or the exact controls.
5. Captures, bosses, and kingdom scope are constrained by DS memory and optimization. Ryv says some captures or bosses may be omitted if a kingdom must be reduced. Sand Kingdom was considered too large and subject to reinterpretation.
6. The creator says the Cap Kingdom shown in the 2023 preview was an early version and later needed a remake. Therefore it is a visual and layout reference, not a final quality target.
7. The interview describes heavy topology optimization and vertex shading as important to making models read correctly on SM64 DS.

## Current implementation on our branch

The branch currently replaces the player-method translation unit through:

- `mods/d_a_ply_methods.cpp`
- `config/arm9/overlays/ov002/delinks.txt`

The injected check is inside `daPly_c::Behavior()`. When Mario is controllable, grounded, moving above a speed threshold, and the controller's normalized vertical input/action edge passes the conditions, it calls `BeginSliding(1)`.

Verified native path:

- `BeginSliding(1)` selects the native `ST_BUTT_SLIDE` state (`data_ov002_02110334`).
- `St_ButtSlide_Init()` uses native animation ID `0x41`.
- This is a native butt-slide bridge, **not yet the custom Odyssey roll** shown in the reference.
- Native dive, ground-pound, long-jump, jump-combo, side-flip, back-flip, wall-jump, spin, swim, and climb state handlers already exist in the player code. Their reuse should be preferred over creating parallel physics/collision systems where semantics match.

The current modded player text range is `0x020bccfc..0x020e6c40`; the retail source range ended at `0x020e6a08`. The mod currently consumes the 0x238-byte (568-byte) extension before the next actor's range. In the current ov002 delinks map, the text allocations are contiguous. Do not append arbitrary methods to this translation unit or move following addresses without regenerating and validating the overlay link layout.

## Cappy constraint

`daObjMarioCap_c` is the existing collectible/player-cap actor. Its implementation has a small table of pre-existing actor states and collectible/pickup behavior. It is not already a complete Odyssey Cappy projectile/capture controller.

A real Cappy implementation needs an explicit lifecycle:

1. launch from Mario with a defined origin, direction, speed, and animation transition;
2. outbound movement with world collision and target/enemy collision;
3. return or orbit behavior, including safe handling if Mario changes state or enters a cutscene;
4. landing/hover behavior that can support a cap-jump window;
5. capture handoff with restoration of Mario's state when capture ends.

Do not claim Cappy or capture works until actor creation, collision, return, and at least one capture target are implemented and tested.

## Implementation order

### A. Movement foundation

- Verify control-mode mappings from the input pipeline; do not assume raw DS key masks equal `ControllerInput` action bits.
- Measure and tune acceleration, max speed, ground friction, air control, braking, slope response, and landing carryover.
- Add the Odyssey roll as its own state behavior (or a deliberately adapted native state), with start/loop/end transitions and recovery to run/idle.
- Wire dive, ground pound, ground-pound jump, long jump, backflip, side flip, wall jump, and triple-jump transitions using existing native states where possible.
- Keep floor, wall, water, and actor collision on the existing engine path.

### B. Cappy

- Create a dedicated Cappy runtime lifecycle rather than treating the collectible cap as if it were already a projectile.
- Add throw, return, hover, cap-jump, and target collision.
- Add the capture state protocol and implement one simple capture target first; then add other targets only when memory and actor budgets are known.

### C. Animation and presentation

- Map every movement state to an animation resource that exists in this ROM or a new optimized resource.
- Verify animation IDs through the runtime animation table; never assume a NARC file index is a `SetAnim` ID.
- Match transitions and timing, not just isolated poses. Keep camera, dust, sound, and landing feedback synchronized with state changes.

### D. Validation gates

- Build with `python tools/rombuild.py --profile mods`.
- Run the repository's ROM-build checks and inspect the modded output.
- Test on emulator, then on original DS hardware. A successful compile alone does not prove the movement feels or behaves correctly.
- Record every move as **implemented**, **built**, and **tested** separately.

## Current status

| Feature | Branch status |
|---|---|
| Input bridge into native slide | Implemented in source; not build- or hardware-verified |
| Odyssey-style roll | Not implemented |
| Full custom movement physics | Not implemented |
| Dive/ground-pound/other move remapping | Not implemented as an Odyssey control set |
| Cappy throw/return/hover | Not implemented |
| Cap-jump | Not implemented |
| Capture system | Not implemented |
| Reference videos transcribed frame by frame | Not yet |

This document is a source-grounded work plan, not a claim that the listed features are complete.
