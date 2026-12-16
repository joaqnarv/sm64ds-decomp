# Odyssey DS — Cappy Cap Jump prototype (v2.7)

## Scope

This milestone adds the first source-level Cap Jump interaction to the existing Cappy actor lifecycle. It continues the v2.6 branch; it does not restart Mario's movement work.

## Behavior added

When the existing Cappy actor is in hover phase `0xc6`:

- Cappy remains stationary during the hover window.
- If Mario is airborne, descending (`mSpeed.y < 0`), and crosses the Cappy height within the current horizontal catch radius, the player enters the native jump state.
- The jump combo is reset before the state change.
- A stronger upward impulse (`0x38000`, Fix12) is applied after the native jump initializer.
- Cappy transitions into the existing return phase `0xc7`.
- If no Cap Jump occurs, the hover expires after 30 update frames and Cappy returns.

The implementation uses the existing engine helpers and actor lifecycle. It does not introduce a new actor or alter retail `src/` files.

## Exact source location

- `mods/d_a_ply_methods.cpp`
- Cappy lifecycle block in `daPly_c::Behavior()`
- New hover interaction in phase `0xc6`

## Verification status

- GitHub source update: committed.
- Static patch check: the intended hover block was found exactly once and replaced exactly once.
- ROM compilation: not run.
- Emulator / original Nintendo DS: not tested.
- Feel, collision tolerances, bounce height and hover duration: provisional tuning values.

This is a source-level prototype, not a verified playable ROM feature. The branch's player overlay allocation has not been confirmed against the compiled object size after this change.

## Next work — movement and Cappy before worlds

1. Validate Cap Jump against real player/Cappy collision in a mod-profile build.
2. Audit every Mario move separately: input mapping, state transition, physics, animation, landing/recovery and camera.
3. Replace the stock butt-slide clip used by the roll prototype with a verified Mario BCA animation or a new compatible clip.
4. Complete Cappy's dedicated visuals, return/catch feedback, and exceptional cleanup paths.
5. Harden Goomba capture so actor AI, collision, death, area changes and Mario restoration are handled safely.
6. Only after these systems pass build and runtime gates, begin kingdom and boss production.
