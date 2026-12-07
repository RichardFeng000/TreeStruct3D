# TreeStruct3D - Structural Edit Lab (Assignment 4 Alpha 2)

A complete local inspection loop: **Start -> narrow/wide variants -> detect a fault -> recover -> Finish -> export or restart**. Procedural generation and rendering both run in the build. No runtime AI key or network dependency is required.

## Requirements and launch

- Python 3.10+ and official Blender **5.0.0**.
- A desktop browser with WebGL. Three.js, OrbitControls and GLTFLoader are bundled.
- Extract the entire ZIP. From its `TreeStruct3D-Alpha` directory run `python3 start.py` (Windows: `python start.py`). Open **http://127.0.0.1:8768/**.
- macOS's standard Blender path is detected automatically. Otherwise set `TREESTRUCT3D_BLENDER` to your executable. macOS/Linux example: `export TREESTRUCT3D_BLENDER="/Applications/Blender.app/Contents/MacOS/Blender"`. Windows PowerShell example: `$env:TREESTRUCT3D_BLENDER="C:\Program Files\Blender Foundation\Blender 5.0\blender.exe"`.
- If the port is busy: `python3 start.py --port 8770`, then open http://127.0.0.1:8770/.
- Keep the terminal running. Ctrl+C stops the service. This is a local Blender-backed application, not a static hosted webpage.

## Two-minute reviewer walkthrough

1. Click **Start inspection**. Wait for the default preview: frame width 4.40 source units, 5/5 anchor pairs pass.
2. Click **Narrow**: width becomes 3.52; depth and height stay fixed. All five pairs pass.
3. Click **Wide**: width becomes 5.28; all five pairs pass. Toggle **Default outline** to compare against the initial model. Select a semantic part from the tree or by clicking the model.
4. Enable **Lift seat: fault test**. The seat visibly floats. Only the Seat cushion pair fails (gap 0.65 source units); 4/5 pairs pass.
5. Click **Recover attachment**. All five pairs pass again. Finish is enabled only after steps 2-5 have completed successfully.
6. Optionally click **Measure 3 rebuilds** for repeated request-to-preview timings. This uses actual Blender rebuilds, not a fabricated delay.
7. Click **Finish inspection**. Download the evidence JSON and final GLB. Use **New inspection** to restart at defaults.

## What is being checked

The worker executes the adapted generated program from an empty scene. Before display normalization, in that same execution, it computes world-space authored anchor pairs and BVH nearest-surface distances on the original mesh polygons. Each pair passes if both anchors lie on their own surfaces and their world-space gap is at most `1e-5` source units. A coincident surface point is a local contact witness. Five pairs correspond to four declared parent-child edges, because the paired armrest mesh has two anchors.

The response includes the exact parameters, unique execution ID, per-pair results, base-frame dimensions and SHA-256 of the exported GLB. These results belong to the geometry returned in that response. The app replaces the preview only after the GLB loads and presents those same results. The old runtime-graph endpoint remains available through **Advanced inspector**; its separate perturbation tests are not the new lab's acceptance result.

Checks apply to **authored pre-bevel meshes**. They do not certify evaluated bevel surfaces, arbitrary-mesh collision freedom, absence of penetration, complete semantic relationships, or arbitrary generated programs. The course adaptation exposes a frame-width multiplier, not an independently parameterized seat-only width.

## Provenance

The offline GPT-5.5 ArmChair and original inspector were inherited from Assignment 3. Alpha 2 adds a width parameter, propagates width into dependent geometry, and introduces a seat-lift negative control; it does not present those edits as untouched model output. `ArmChair_seed0.original.txt` preserves the inherited source, and `asset-adaptation.diff` records the modifications. There is no new runtime VLM generation. Original licenses and notices are retained. `provenance.json` and `verification/` describe the inherited baseline; `alpha_changes.json`, `alpha_manifest.json`, `verification-alpha2.json` and `UI-verification-alpha2.json` describe this release.

## Stability and limits

- Width is bounded to [0.8, 1.2] in the UI and backend schema; NaN, infinity and nonnumeric values fall back to defaults. An in-flight request disables edits; failed loads clear the current result. Changing the width marks the old result stale until rebuilt.
- Restart invalidates pending UI responses and removes session/model state, but does not cancel an already running Blender process. New work waits on the server's render lock.
- Render request timing includes server queuing and Blender. Preview timing additionally includes GLB loading and a rendered frame. FPS is requestAnimationFrame throughput, not GPU timer queries. The measurement button runs three warm-session rebuilds; export raw records for reproducibility.
- macOS and the in-app WebGL browser were exercised. Windows/Linux commands are documented but untested. Dense advanced-inspector controls remain outside the guided lab's acceptance scope.
- If WebGL fails, use a browser with WebGL enabled. If Blender fails, the HUD shows the error; retry the rebuild or restart. A missing Blender executable produces a terminal diagnostic.

## Evidence and source

The accompanying report is two pages. `verification-alpha2.json` records five real backend acceptance cases; `UI-verification-alpha2.json` records browser observations. The `evidence/` folder contains actual UI screenshots. `REVIEWER_GUIDE.md` maps rubric requirements to the delivered behavior. The public research baseline is https://github.com/RichardFeng000/TreeStruct3D; new Alpha 2 code is included in this ZIP. Public release hosting is separate from this local package.
