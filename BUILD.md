# Rebuild Bristol · V2 T41q2

The repository includes the prepared spatial inputs, materials, fonts and model generators. You can build the scene offline. The build requires no map account, site photos, third-party Blender add-ons or external Python packages.

### Build or open

Use Python 3.10 or later for the wrapper and Blender 5.3.1 for the scene. The release was built on Windows. Run these commands at the repository root in a fresh folder. Set `BLENDER` to the executable or pass `--blender` if the wrapper cannot find it.

```powershell
python rebuild.py --inputs
python rebuild.py
```

The first command verifies the 59 entries in [ASSETS.sha256](ASSETS.sha256). The second creates `outputs/v2-t41q2.blend`. It stops if that file exists. Save your own changes under a separate name. To skip the build, put the [release file](https://github.com/RyanLZ1234/Bristol-After-the-Rain/releases/download/v2-t41q2/v2-t41q2.blend) at that path.

### Inspect and render

Run each optional command independently. Keep the source files and input data at the same revision as the scene.

```powershell
python rebuild.py --reuse --check
python rebuild.py --reuse --views
```

The checks write the [scene fingerprint](CHECKS.md), run 14 diagnostics and save relevant tables under `checks/`. The second command renders 20 timeline views and the separate College Green portrait. The additional `--reuse --rays` option runs a slow camera and route sweep. It is separate from the 14 release tests.

For the university and Queen’s Road views used on the home page, run this command with Blender on the PATH. The camera changes are confined to the render process.

```powershell
blender -b --factory-startup --python-exit-code 2 outputs/v2-t41q2.blend -P inspection.py -- previews/campus 1680 20 "lecture41/west+tower,roofline41/site,lodge41/drive,brown41/ascent,brownDetail41/porch"
```

In Blender, press **Numpad 0** to switch camera view, **Z → Rendered** for the material preview and **F12** for the active view. Leave camera view before starting **View → Navigation → Walk Navigation**. [Readme.txt](Readme.txt) includes navigation tips and camera numbers.

### Source map

| Area | Starting points |
| --- | --- |
| Timeline, cameras, sky | [scene.py](scene.py), [reference_camera.py](reference_camera.py), [light.py](light.py), [inspection.py](inspection.py) |
| Geometry, materials and type | [kit.py](kit.py), [shaders.py](shaders.py), [grades.py](grades.py) |
| Park Street and the viaduct | [parkbed.py](parkbed.py), [realm.py](realm.py), [park_flags.py](park_flags.py), [park_repairs.py](park_repairs.py) |
| Road markings | [road_paint.py](road_paint.py), [road_type.py](road_type.py), [road_skin.py](road_skin.py), [park_mark.py](park_mark.py) |
| Frontages and landmarks | [terrace.py](terrace.py), [mauretania.py](mauretania.py), [wills.py](wills.py), [college.py](college.py), [folk.py](folk.py) |
| Clifton Triangle and Browns | [triangle.py](triangle.py), [brown_city.py](brown_city.py), [brown_loggia.py](brown_loggia.py), [brown_roof.py](brown_roof.py) |
| University district | [north_city.py](north_city.py), [north_street.py](north_street.py), [campus_geography.py](campus_geography.py), [lecture.py](lecture.py), [lodge.py](lodge.py) |
| Prepared spatial data | [DATA.md](DATA.md), [precinct](precinct/), [NOTICE.md](NOTICE.md) |

### Optional browser exporter

The [T39 browser release](https://github.com/RyanLZ1234/Bristol-After-the-Rain/releases/tag/v2-t39) covers the earlier route. This release provides the T41q2 Blender file and source. The experimental browser export remains available to developers with Node.js 24 through `python rebuild.py --reuse --views --walk`. It requires opening renders and substantial memory. The browser export and the extended ray sweep were outside the T41q2 release checks. Keep generated files local and check embedded metadata before sharing your own exports.

### 中文快速操作

只想打开场景时，直接下载本版的 `.blend` 文件，用 Blender 5.3.1 打开。需要重建时，在源码根目录运行 `python rebuild.py --inputs` 核对 59 项输入，再执行 `python rebuild.py`。工程将保存到 `outputs/v2-t41q2.blend`。已有工程请保留原文件名并用 `--reuse`，自行修改前另存为新文件。运行 `python rebuild.py --reuse --check` 可以复查网格、铺装、道路和建筑接地。想单独渲染大学区与 Browns，可用上面的 `inspection.py` 命令。
