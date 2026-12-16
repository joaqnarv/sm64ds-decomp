# Odyssey DS V3.6 — exact live body model handles and initial BCA binding

## Four ordinary character body models identified

The player constructor in `src/game/player/d_a_ply_methods.cpp`,
`daPly_c::func_ov002_020e5948` (overlay address `0x020e5948`), creates
four animated body objects in a loop:

```cpp
mModels.mBodyModels[i] = new dExtAnm2Model_c;
mModels.mBodyModels[i]->SetFile(
    dExtSimpleModel_c::LoadFile(*data_ov002_0210a68c[i]), 1, 1);
mModels.mBodyModels[i]->Func_020162C4(
    (BCA_File *)data_ov002_020ff480[i + 0xC4]->filePtr, 0, 0x1000, 0);
```

The four model handles in `data_ov002_0210a68c` resolve to these model
resource IDs, in player-character order:

| Character slot | Handle | Resource ID |
|---:|---|---:|
| 0 | `data_ov002_0210ec50` | `0x8083` |
| 1 | `data_ov002_0210ebb8` | `0x8080` |
| 2 | `data_ov002_0210ec60` | `0x80ba` |
| 3 | `data_ov002_0210e818` | `0x80c4` |

The fifth model slot is the metal-Wario model:
`data_ov002_0210e780` = `ASSET_WARIO_METAL_MODEL_BMD`, installed into
`mBodyModels[4]` when that optional resource is loaded.

## Initial animation bindings

The same constructor seeds the four ordinary body models with BCA resources
from `data_ov002_020ff480[i + 0xC4]`. Later, `SetAnim(animId, ...)` selects
the animation for a character through
`data_ov002_020ff480[(animId << 2) + (character & 3)]` and calls the selected
body model's `SetAnim`.

This establishes the runtime model/animation path and exact model resource
IDs. It does **not** yet establish the human-readable filenames or the bone
hierarchy of resources 0x8080, 0x8083, 0x80ba and 0x80c4. The earlier
`b_mario_all/body/head_cap` sample files are separate handles and must not
be substituted for these live body models.

## Immediate next step

Resolve the four model IDs in the ROM's NitroFS/FAT and decode the matching
BMDs. Then parse their bone records and verify the BCA track count and index
mapping. Only after that should the first custom Roll BCA be authored.

No ROM assets were committed or modified. No game build or emulator test was
performed.
