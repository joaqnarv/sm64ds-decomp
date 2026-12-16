# Odyssey DS V3.4 — complete player BCA inventory

## Corpus scan

A fresh NitroFS scan of the supplied European ROM found 154 BCA files under
`data/player/`. All 154 resources were decoded from the ROM and their BCA
headers and trailing track tables were inspected.

| Track records inferred from BCA tail table | Files |
|---:|---:|
| 16 | 151 |
| 1 | 3 |
| **Total** | **154** |

The three one-track resources are:

| File | Frames | Looping |
|---|---:|---|
| `b_mario_start.bca` | 50 | no |
| `Y_egg_run.bca` | 12 | yes |
| `Y_egg_wait.bca` | 12 | yes |

The remaining 151 files carry 16 track records. Examples include
`su_run.bca` (30 frames, looping), `su_wait.bca` (120 frames, looping),
and `su_jump.bca` (11 frames, one-shot).

## Interpretation

This corpus-wide result corrects an overly broad interpretation in the
earlier V3.2 note: the 16-track table is not an isolated anomaly in three
sample clips. It is the normal layout for nearly all player BCA files in this
ROM. The three Mario BMD resources still report one bone each, while
`wario_metal_model.bmd` reports 16.

The BCA format has no explicit track-count field in its header. The count
above is inferred from the trailing table length after the `boneTracks`
offset, and is valid for these files because the table occupies the remainder
of each decoded BCA file in exact 0x24-byte records.

This still does not identify which BMD is paired with each BCA at runtime.
The engine traverses the BMD bone hierarchy and samples the same-index BCA
track. A one-bone BMD therefore reads track 0 only. Whether the Mario-named
BMDs are the live gameplay body models, menu models, or a special component
remains unresolved. The model-construction function and its resource IDs must
be traced before changing any animation binding.

## Next investigation

1. Recover the player constructor/model-loader resource table from overlay
   ov002 and the `data_ov002_020ff480` file table.
2. Resolve the exact BMD resource selected for the ordinary Mario body.
3. Trace whether the separate head models have their own animation paths.
4. Identify which BCA resources are loaded for Mario locomotion and how many
   bones the corresponding live model exposes.
5. Only then create a replacement Roll clip and map the remaining moveset.

No ROM assets were added to the repository. The ROM was not modified. No
ARM9/overlay build or emulator test was performed.
