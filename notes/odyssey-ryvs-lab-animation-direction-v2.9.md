# Odyssey DS — Ryv's Lab animation direction (v2.9)

## Goal

All Mario and Cappy animations in this project must follow one consistent visual direction inspired by the movement shown in Ryv's Lab's Super Mario Odyssey DS videos. The videos are visual references for timing, silhouette, anticipation, follow-through, transitions and overall character feel. They are not a source for ripping animation files or copying a creator's original assets.

This is an animation specification and production gate, not a claim that all clips have already been authored or integrated.

## Reference principles

Use these principles across the full moveset:

1. **Readable silhouette:** each move must be recognizable from Mario's outline, even at DS resolution.
2. **Anticipation:** use a short preparatory pose before high-energy actions (throws, dives, ground pound, long jump, rolls).
3. **Clear action arc:** poses should communicate take-off, peak/apex, contact and recovery instead of switching abruptly between unrelated clips.
4. **Follow-through:** cap, hands, feet, head and torso should settle after the main action; avoid a rigid stop.
5. **Momentum continuity:** transitions should preserve the direction and energy of the movement. Do not make the animation imply a sudden stop when the physics retain speed.
6. **Ground contact:** feet and body should respond to landing, slopes and slide contact; avoid visible foot skating where practical.
7. **Consistent timing:** use short snappy transitions for quick actions and longer arcs for jumps, dives and recovery. Tune in-game after build rather than treating frame counts as final.
8. **DS constraints:** prioritize strong key poses and economical bone motion over subtle detail that cannot read on the DS screen.

## Full animation coverage matrix

| Family | Required clips / phases | Visual direction | Current project note |
|---|---|---|---|
| Locomotion | idle, start, walk, run, brake, turn, skid, pivot | Relaxed idle; forward lean and clear arm/leg opposition while running; braking compresses before settling. | Native clips exist; map and tune before replacing. |
| Jump family | jump anticipation, take-off, rise, apex, fall, land, landing recovery | Compact take-off, readable airborne tuck, distinct apex, feet-first landing and quick recovery. | Native jump states are reused; clip/state mapping needs verification. |
| Advanced jumps | double jump, triple jump, backflip, sideflip, long jump, wall jump | Each gets a distinct silhouette; long jump is forward and extended, backflip rotates backward, sideflip has lateral arc. | Some native states reused; Odyssey-specific pose pass required. |
| Air actions | dive, downward dive, dive recovery, air turn | Reach forward with head/torso leading; legs trail; preserve facing and momentum. | Dive is prototype/native reuse; no confirmed custom clip set. |
| Ground actions | crouch, ground pound wind-up, ground pound fall, impact, recovery, ground-pound jump | Clear compact wind-up, vertical fall pose, strong compressed impact, quick recovery. | Ground pound uses native sequence; review all phases. |
| Roll / slide | roll start, tucked roll loop, roll exit, slope slide, skid recovery | Compact curled silhouette; body rotation must agree with travel direction; unroll smoothly. | Current Roll uses stock ButtSlide clip 0x41 plus procedural pose. Replace with a dedicated compatible BCA. |
| Cappy | throw anticipation, throw release, follow-through, aim/hold, recall, catch | Throwing arm leads; torso counter-rotates; hand and head track the cap; catch has a readable hand/hat settle. | Actor lifecycle prototype exists; dedicated Mario clips and cap visuals remain. |
| Cap Jump | contact anticipation, bounce compression, rebound, air recovery | Brief contact pose followed by a springy upward extension; avoid a generic ordinary-jump look. | Source bounce impulse exists; animation is not custom yet. |
| Capture | capture entry, possession idle, move, turn, jump, damage/stun, exit | Entry clearly communicates possession; captured form must not look like Mario's ordinary run cycle. | Goomba controller prototype; captured-form animation system not complete. |
| Interactions | pickup, throw object, push, pull, ledge grab, climb, pole swing, swim, underwater turn | Clear hand placement and weight shifts; preserve contact with the interacted object. | Audit individually against available skeleton/bone support. |
| Reactions | small hit, knockback, wall impact, fall, death, respawn | Strong readable recoil and controlled return to neutral. | Native clips may be reused where appropriate; full mapping pending. |
| Transitions | enter/exit every move, interrupt, cancel, respawn reset | Blend or deliberately snap only when the reference motion calls for it; reset procedural bone offsets on every exit. | A cross-state cleanup pass is required. |

## Bone and animation authoring rules

- Confirm the actual Mario skeleton and bone indices from the BMD before authoring any new BCA. Do not assume a bone index from a comment alone.
- Keep animation data compatible with the verified DS BCA format and the target model's joint count.
- Separate root/player physics from visual bone motion. A pose must not silently alter collision or movement.
- Procedural rotations must be additive to the correct base pose and must be reset when the state ends, is interrupted, Mario is captured, or Mario respawns.
- Avoid writing the same bone channels from multiple state handlers in one update.
- Every new clip needs a name, intended state, duration, loop flag, start/end pose, and transition destinations.
- Reuse a native clip only when its silhouette and timing genuinely fit the move. Otherwise author a new compatible clip.

## Production order

1. Audit the actual Mario BMD skeleton, BCA format, animation table and state-to-animation bindings.
2. Build a reference board from the Ryv's Lab videos for each move family: start pose, action pose, apex/contact pose and recovery pose.
3. Fix the highest-visibility gap first: Roll's dedicated curled animation.
4. Create and validate the locomotion/jump transition set.
5. Create the full air/ground advanced-move set.
6. Create Mario's Cappy throw, aim, recall, catch and Cap Jump clips.
7. Create capture entry/exit and captured-form clips for each supported enemy.
8. Finish reactions, interactions and edge-case transitions.
9. Review every animation in motion at native DS resolution and revise timing/poses based on runtime footage.

## Acceptance checklist per animation

- [ ] Recognizable silhouette at native DS resolution.
- [ ] Anticipation, action and recovery are visually distinct where appropriate.
- [ ] Start and end poses connect to the neighboring state.
- [ ] Root motion and physics remain controlled by the gameplay state, not the clip.
- [ ] No unintentional foot sliding or floating at ground contact.
- [ ] Procedural offsets are reset on normal exit, interruption, capture and respawn.
- [ ] BCA passes structural validation and matches the verified skeleton.
- [ ] Tested in a built ROM/emulator; mark as unverified until this happens.

## Evidence boundary

The interview with Ryv confirms that custom player physics were an early priority because they shape level design and the overall gameplay feel. It does not document a complete animation rig or provide permission to reuse the creator's animation files. Therefore this guide treats the videos as visual motion references and requires original, DS-compatible animation work.

No new BCA assets are claimed by this document. No ROM build or emulator test is claimed.
