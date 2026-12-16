# Bristol / After the Rain

**College Green → Park Street → Wills Memorial Building → Clifton Triangle & the University of Bristol**

[中文介绍](README.zh-CN.md) · [Download V2 T41q2](https://github.com/RyanLZ1234/Bristol-After-the-Rain/releases/tag/v2-t41q2) · [Build offline](BUILD.md) · [Scene checks](CHECKS.md) · [Data](DATA.md) · [Credits](NOTICE.md)

![Park Street at Great George Street, looking uphill towards the Wills tower](gallery/park-street.jpg)

Start at College Green after a shower. Cross the iron viaduct, climb past the shops on Park Street and look up at the Wills tower. At the top you can follow Queen’s Road to the arcades at Browns or turn uphill towards the university. The streets, buildings and hills in these views share one editable Blender scene.

### Explore the model

**[Download the Blender scene · 1.31 GB](https://github.com/RyanLZ1234/Bristol-After-the-Rain/releases/download/v2-t41q2/v2-t41q2.blend)** · [SHA-256](https://github.com/RyanLZ1234/Bristol-After-the-Rain/releases/download/v2-t41q2/SHA256SUMS.txt) · [Source at this release](https://github.com/RyanLZ1234/Bristol-After-the-Rain/tree/v2-t41q2)

Open `v2-t41q2.blend` in Blender 5.3.1. The file contains its textures, overcast sky and fonts. The opening viewport uses solid shading. Choose **Z → Rendered** to see the wet stone and road surfaces, or **F12** to render a camera view.

- Use **Numpad 0** for the active camera. Frames **1–100** select viewpoints. Try **2** for the cathedral, **3** for City Hall, **8** for Park Street and **11** for Wills.
- Scrub **101–681** to travel about 580 m along the original route. Leave camera view before using **View → Navigation → Walk Navigation**. Move with **W A S D**, look with the mouse, use **Q / E** for height and the wheel for speed.
- The [older browser walk](https://github.com/RyanLZ1234/Bristol-After-the-Rain/releases/tag/v2-t39) shows the T39 street only. The campus expansion is in the T41q2 Blender scene.

| College Green | Wills Memorial Building |
| --- | --- |
| ![College Green with wet road markings](gallery/college-green.jpg) | ![Wills tower and the Great Hall seen from the street](gallery/wills.jpg) |

<details>
<summary>More from Park Street · Masonic Hall, rooftops and the passage at 40A</summary>

| The circular portico | Copper roof and skylights |
| --- | --- |
| ![Masonic Hall at street level](gallery/masonic-hall.jpg) | ![Masonic Hall from above the bridge](gallery/masonic-roof.jpg) |
| **The street from above** | **Folk House passage** |
| ![Roofs on the way up Park Street](gallery/roofs.jpg) | ![The covered route into Folk House](gallery/folk-house.jpg) |

</details>

### The university and Queen’s Road

The newest work follows University Road past the School of Geographical Sciences and the former lecture theatre. Look for the changes in masonry across the gateway and the lantern over the hall. Farther north, the ground rises towards the entrance to Royal Fort.

| University Road | The old lecture theatre |
| --- | --- |
| ![University Road looking uphill past the gate](gallery/university-road.jpg) | ![Pointed arches along the lecture theatre](gallery/lecture-theatre.jpg) |
| **Roof lantern and connecting ranges** | **Royal Fort entrance** |
| ![The lecture theatre roof from above](gallery/university-roofs.jpg) | ![The approach to Royal Fort Lodge](gallery/royal-fort.jpg) |

![Browns on Queen’s Road with the Wills tower beyond](gallery/browns.jpg)

Browns occupies the former museum and library. Its stairs rise from the pavement through a stone arcade to a recessed doorway. The terrace, carved capitals and intersecting roof slopes can be inspected from both sides.

| Inside the arcade | Over the street corner |
| --- | --- |
| ![Carved capitals and the Browns sign](gallery/browns-porch.jpg) | ![Hipped roofs above Browns and its terrace](gallery/browns-roof.jpg) |

### How it was built

Python generates the Blender scene from prepared OpenStreetMap geometry and Environment Agency LiDAR, with individual façade studies, stone courses, weathering, kerbs and fitted paving. The saved model has **35,807,686 mesh polygons** counted once per mesh and **19,950 objects** in the street scene. See [what was tested](CHECKS.md) and [how to reproduce it](BUILD.md).

This is an exterior study in progress. Traffic and people are static. Some rear elevations, roof details and outlying blocks are approximate. Shop displays have limited depth, and the scene combines observations made at different dates.

© [OpenStreetMap contributors](https://www.openstreetmap.org/copyright) · [ODbL 1.0](https://opendatacommons.org/licenses/odbl/1-0/). Contains Environment Agency information © Environment Agency copyright and/or database right 2022, [OGL v3.0](https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/). Textures and sky by [Poly Haven](https://polyhaven.com/) under CC0. [Credits and reuse](NOTICE.md).
