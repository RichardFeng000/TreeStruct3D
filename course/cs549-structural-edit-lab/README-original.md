# TreeStruct3D: original inspector demo

This package contains the existing TreeStruct3D interactive inspector and a previously generated GPT-5.5 ArmChair program. It does not use the separate `course_mvp` demonstration. The original implementation files are copied without modification. See `provenance.json` for source hashes.

Source repository: https://github.com/RichardFeng000/TreeStruct3D

## Requirements

- Python 3.10 or later.
- Blender **5.0.0**. The original inspector checks this version; a different Blender version may be rejected.
- A browser with WebGL support.

The server uses the Python standard library. Three.js and its required modules are included locally. No pip/npm installation or model API key is needed for this prepared asset.

## Run on macOS or Linux

Extract the ZIP, open a terminal in the extracted `TreeStruct3D-original-inspector` directory, and set the path to your Blender 5.0.0 executable. For example, on macOS:

```sh
export TREESTRUCT3D_BLENDER="/Applications/Blender.app/Contents/MacOS/Blender"
python3 visual_validation/algorithm/model_playground.py --dataset demo_assets/ArmChair_seed0 --dataset-label "Generated ArmChair" --port 8765 --render-timeout 120
```

On Linux, use the actual executable path, for example `/opt/blender-5.0.0/blender`. Then open http://127.0.0.1:8765/ in your browser. Keep the terminal running; Ctrl+C stops the server.

## Run on Windows (PowerShell)

Open PowerShell in the extracted directory. Adjust the installed Blender path:

```powershell
$env:TREESTRUCT3D_BLENDER="C:\Program Files\Blender Foundation\Blender 5.0\blender.exe"
python visual_validation/algorithm/model_playground.py --dataset demo_assets/ArmChair_seed0 --dataset-label "Generated ArmChair" --port 8765 --render-timeout 120
```

Open http://127.0.0.1:8765/. Windows has not been tested during this verification; the documented command uses the existing cross-platform server.

## Walkthrough

1. Select the Generated ArmChair source and ArmChair model if not selected automatically. Allow the first Blender preview and runtime graph to finish.
2. Orbit the model and inspect its five semantic groups: base frame, paired armrests, seat cushion, reclined backrest, and front ottoman.
3. Select a part to inspect its geometry and hierarchy. Inspect the authored anchor relationships.
4. Change the base frame's native scale to 0.8 or 1.2 and rebuild the preview. The server executes the full generated source from an empty Blender scene and exports a fresh GLB.
5. Reset parameters to restore the default model.

## What has been verified

The original checkout produced fresh GLBs at base-frame scales 1.0, 0.8, and 1.2. Separately, the original runtime graph verified four declared shared-anchor relationships and passed the built-in 1.35x perturbation test for all five parts. Evidence is included in `verification/`.

The runtime graph endpoint tests the source program independently: it does **not** accept the current edited preview parameters. Its results must not be described as validation of each displayed edited state. A width-only control, automatic validation of that exact regenerated state, repeated end-to-end performance measurements, viewport FPS, and the course stress-test video remain pending.

## Troubleshooting

- Version error: point `TREESTRUCT3D_BLENDER` to Blender 5.0.0, not another installed Blender version.
- Port occupied: change `--port 8765` to another free port and open that port in your browser.
- Slow first load: Blender must execute the program and the runtime probe. Read terminal diagnostics and wait for completion.
- Only the supplied generated program is curated for this package. Other generated programs can have source assertions or exporter compatibility problems.

See LICENSE, NOTICE, and THIRD_PARTY_NOTICES.md for licensing information.
