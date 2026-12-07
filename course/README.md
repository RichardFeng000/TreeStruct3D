# Course adaptation: CS 549 Structural Edit Lab

[`cs549-structural-edit-lab/`](cs549-structural-edit-lab/) is the interactive
application built on TreeStruct3D for Rutgers CS 549 (AI for Visual Computing,
Fall 2026). It is separate from the research pipeline in
[`TreeStruct3D/`](../TreeStruct3D/) and [`visual_validation/`](../visual_validation/)
and does not change either of them.

The lab loads one curated, previously generated GPT-5.5 ArmChair program. A user
changes its frame width. Blender 5.0.0 then re-executes the program from an empty
scene, and the browser shows the regenerated GLB together with five anchor-pair
checks computed in that same execution. The loop is: start, narrow and wide
variants, a lifted-seat fault test, recovery, finish, and evidence export.

The folder contents are identical to the `TreeStruct3D-Alpha.zip` release
(SHA-256 `3e0d99a5bfb8bb4c7e0cdb7e6a92c710f870b32f05c6e903dd18083a379dcd2b`),
plus a `.gitignore` for runtime caches.

## Run

Requirements: Python 3.10+ (standard library only), official Blender 5.0.0 and a
desktop browser with WebGL.

```sh
cd course/cs549-structural-edit-lab
export TREESTRUCT3D_BLENDER="/Applications/Blender.app/Contents/MacOS/Blender"  # if not at the default macOS path
python3 start.py
```

Open http://127.0.0.1:8768/. Use `python3 start.py --port 8770` if the port is
busy. Windows and Linux commands are in the folder's
[README](cs549-structural-edit-lab/README.md), but only macOS has been tested.

## Scope

The checks cover five authored anchor pairs on pre-bevel meshes for one chair,
and the only edit is frame width. A pass shows local contact between declared
parts. It does not show collision freedom or full semantic correctness.
