# Rebuild the street

The working scene is created locally from this checkout. It needs no web requests, map tokens or third-party Blender add-ons. The prepared data are described in [DATA.md](DATA.md). No site photographs are needed.

### Requirements

- Python 3.10 or newer for the command-line wrapper. It uses the standard library.
- Blender 5.3.1 for geometry, shading and rendering. This build was tested on Windows with an NVIDIA GPU. Blender can fall back to CPU rendering.
- Node.js 24 for the optional WebGL walk. The exporter uses built-in modules and plain WebGL. No npm installation is needed.

Run from the repository root in a fresh folder. If Blender is installed outside the default location, set the environment variable `BLENDER` to the full path of the executable, or pass `--blender`. Start by verifying the 35 cached inputs.

```powershell
python rebuild.py --inputs
python rebuild.py
```

The second command creates `outputs/v2-t39.blend`, reopens it and checks the cameras, route and packed dependencies. It stops if the output already exists. Preserve handwritten edits under another filename. To work from the release instead, copy the .blend file to the same path and add `--reuse` to the next command.

```powershell
python rebuild.py --reuse --check
python rebuild.py --reuse --views --walk
```

The check runs independent mesh, paint, vehicle and pedestrian route diagnostics. Inspect the log and the CSV files in `checks/`. The view pass renders 20 landscape images and a portrait. The walk pass packs the mesh, navigation grid, reduced material maps and available views into `outputs/v2-t39-walk.html`. It verifies the embedded data and samples routes in both directions. To save rendering time, omit `--views`. A walk without stills has no high-resolution gallery.

The Blender scene uses shared meshes and live editable type. For the street view, go to frame 1. For the long-lens view choose the **College Green / Portrait** scene. Inspect the model using the Rendered shading mode to see water, windows and material weathering. The realtime viewer uses a different shading pipeline.

### Where to work

| Change | Start here |
| --- | --- |
| Cameras, timeline and lighting | [scene.py](scene.py), [reference_camera.py](reference_camera.py), [light.py](light.py) |
| Geometry, materials, fonts | [kit.py](kit.py), [shaders.py](shaders.py), [grades.py](grades.py) |
| Terrain and viaduct | [parkbed.py](parkbed.py), [realm.py](realm.py) |
| Road paint and lettering | [road_paint.py](road_paint.py), [road_type.py](road_type.py), [road_skin.py](road_skin.py) |
| Street frontage | [terrace.py](terrace.py), [terrace_plan.py](terrace_plan.py), [college_front.py](college_front.py), [mauretania.py](mauretania.py) |
| Landmarks and side streets | [wills.py](wills.py), [college.py](college.py), [parkrow.py](parkrow.py), [folk.py](folk.py) |
| Street life and trees | [activity.py](activity.py), [streetlife.py](streetlife.py), [vehicles.py](vehicles.py), [trees.py](trees.py) |
| Browser navigation | [walk_export.py](walk_export.py), [walk_grid.cjs](walk_grid.cjs), [walk.js](walk.js) |

### 中文快速操作

在仓库根目录打开 PowerShell，先装 Blender 5.3.1 和 Python 3.10 以上版本。执行 `python rebuild.py`，完成后在 `outputs` 找到可编辑工程。脚本不会覆盖已有模型。需要从发布版继续时，先把下载的工程放到 `outputs/v2-t39.blend`。再装 Node.js 24，运行 `python rebuild.py --reuse --views --walk` 导出漫游页面。生成的页面可以离线打开。
