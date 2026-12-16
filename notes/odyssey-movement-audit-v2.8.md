# Super Mario Odyssey DS — movement audit (v2.8)

Branch audited: `odyssey/cappy-cap-jump-v2.7`
Base source: `mods/d_a_ply_methods.cpp`
Audit type: source inspection only. No ROM build or runtime test was performed.

## Executive result

The movement work is not starting from zero. The branch already contains native SM64DS state reuse plus several Odyssey-specific input and transition prototypes. The next safe milestone should focus on animation/state correctness and runtime validation, not adding kingdoms.

## Move-by-move audit

| Move / system | Current implementation found | Status | Remaining work |
|---|---|---|---|
| Basic run / walk / jump / fall / landing | Existing retail player state machine and movement handlers are retained. | Native foundation | Verify Odyssey tuning and animation mapping in a build; do not replace the retail state machine wholesale. |
| Long Jump | In `daPly_c::Behavior()`, moving + crouch held + jump pressed enters native `St_LongJump` state (`data_ov002_0211055c`). | Connected at source level | Confirm exact control mapping on target profile; tune launch/air control and verify landing/recovery in runtime. |
| Dive | V2.1 movement work maps Dive to native player state `data_ov002_021105bc` (Dive init, slide main). | Prototype/native reuse | Audit its trigger, air/ground eligibility, momentum preservation, landing and recovery together; confirm it is not confused with the stomach-slide state. |
| Ground Pound | Uses native `St_GroundPound` state and existing impact notification / animation sequence. | Native foundation | Verify input mapping, descent speed, impact timing and camera response. |
| Ground Pound Jump | During the short post-impact window, jump input resets combo and enters native Jump with upward impulse `0x28000`. | Source prototype | Test window length, floor contact, animation and repeated-input edge cases. |
| Ground Pound → Roll cancel | During the same recovery window, crouch held + mapped cap/attack action enters the slide/roll path. | Source prototype | Check input priority against Cappy throw/recall and ensure no accidental attack/throw. |
| Roll | Down + mapped jump while grounded and moving enters native ButtSlide; a short pitch rotation and spine/head pose are layered over it. | Motion prototype only | Replace stock butt-slide animation 0x41 with a verified curled-roll BCA; check floor-normal interaction, slope transitions, interruption and cleanup. |
| Cap Throw / Cappy flight | Reuses retail Mario-cap actor; custom phases: `0xc5` outbound, `0xc6` hover, `0xc7` return, `0xc8` capture. Outbound lasts up to 18 updates and ends on collision. | Source prototype | Dedicated Odyssey-like cap visuals, throw pose, hit feedback, reliable collision filtering, and real build/runtime validation. |
| Cappy hover / Cap Jump | Hover lasts up to 30 updates. Descending Mario within vertical/horizontal thresholds enters native Jump with impulse `0x38000`; Cappy returns. | Source prototype | Tune collision window and bounce, prevent false triggers, validate frame order and animation/camera response. |
| Cappy recall / catch | Attack action while Cappy is active changes phase to return; return steers toward Mario and destroys actor near player, restoring cap flag. | Source prototype | Verify all cleanup paths: death, warp, area change, actor deletion, pause/cutscene and failed spawn. Add catch feedback. |
| Goomba capture | Cappy collision accepts only a small, living Goomba below tumble state. Mario is hidden/locked; player input drives Goomba movement and jump; attack exits. | First capture prototype | Goomba's own Behavior still runs. Resolve AI/state ownership and collision/hazard behavior; restore Mario reliably on every exit; test deletion/death/area changes. |
| Other captures | V2.2 capture definitions include Koopa, Bullet Bill, Lakitu, Chain Chomp and Box. | Definitions/contracts only | No complete per-actor controllers or verified gameplay integrations established by this audit. Implement only after capture lifecycle is hardened. |

## Important source observations

- Long Jump and Roll checks execute in the player update before the current state's main handler.
- The Roll visual phase uses `mStateStep` in the grounded ButtSlide state. It rotates the player and writes spine/head pose fields, but still plays stock animation 0x41.
- Ground Pound Jump and its roll cancel share a short impact recovery window based on `mStateTimer`; the source comment states the timer is decremented before state dispatch.
- Cappy reuses the retail cap actor `daObjMarioCap_c`; it is not yet a dedicated Odyssey Cappy actor/model.
- The capture prototype directly changes Goomba state and player control/opacity. Since Goomba's normal actor Behavior remains active, state conflicts are a known integration risk.
- The custom player code is in `mods/`; retail `src/` was not changed by this milestone.

## Priority order

1. Build the current mod profile and measure the player overlay. The player overlay allocation is a hard gate; source changes alone do not prove it fits.
2. Validate the input bit meanings and priority on the intended controller profile.
3. Finish Roll animation and state cleanup.
4. Harden Cappy throw, hover, Cap Jump, return and catch lifecycle.
5. Harden Goomba capture against its normal AI, collision, hazards, death and actor removal.
6. Implement additional capture controllers one by one, each with explicit enter/control/exit/restore behavior.
7. Only after these systems compile and pass runtime checks should kingdom and boss production begin.

## Verification boundary

This audit is based on the checked-in source and prior milestone notes. It is not evidence that any listed prototype is playable. No compiler, linker, ROM patch, emulator, or original DS test was run for this audit. The player overlay's post-change size remains unverified.
