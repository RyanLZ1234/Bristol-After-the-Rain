# Bristol / After the Rain

**College Green → Park Street → Wills Memorial Building**

[中文介绍](README.zh-CN.md) · [Build from source](BUILD.md) · [Survey and terrain](DATA.md) · [Credits and reuse](NOTICE.md)

![A wet Park Street climbing towards the Wills Memorial Building, with the portico of Masonic Hall on the left](gallery/park-street.jpg)

Start beside the lawn at College Green. Follow the wet asphalt over the iron viaduct, turn into the passage at 40A or climb towards the tower. This is an evolving 3D study of Bristol, built in Blender and Python from the street outwards. All the views on this page come from one editable scene.

### Explore the street

Choose **Releases** on the repository page and look for **v2-t39**.

| To | Download | First step |
| --- | --- | --- |
| Walk in a browser | `Bristol-Walk-v2-t39.zip` | Extract the ZIP and open `After-the-Rain.html` in a desktop browser with hardware acceleration. |
| Edit or render | `v2-t39.blend` | Open in Blender 5.3.1. Both the street and portrait scenes include their textures and typefaces. |
| Build locally | This repository | Use [the offline build instructions](BUILD.md). |

In the browser, drag to look around and use **W A S D** to move. **G** toggles flight, **Q / E** change height and **C** opens the camera list. Use **R** for Cycles stills and **M** for the map. In Blender, the first 100 frames are individual camera views. Frames 101–681 move roughly one metre at a time. Choose **View → Navigation → Walk Navigation** to leave the route.

| The street at College Green | Wills Memorial Building |
| --- | --- |
| ![Red bus bay, shopfronts and Royal Mail pillar box](gallery/college-green.jpg) | ![Stone crown seen from above the university](gallery/wills.jpg) |
| **Masonic Hall at the portico** | **The same corner from above** |
| ![Entrance columns, arched cornice and the corner return](gallery/masonic-hall.jpg) | ![Patinated roof, skylights and rear wall](gallery/masonic-roof.jpg) |
| **Behind the main street** | **The passage at 40A** |
| ![Slate roof slopes, chimney stacks and rear plots](gallery/roofs.jpg) | ![Shop passage looking towards the courtyard](gallery/folk-house.jpg) |

### What the model covers

The route runs for about 580 m. OpenStreetMap supplies the plan geometry and Environment Agency LiDAR informs the terrain and roof heights. The scripts generate individual façades, shop windows, signs, roof fittings, stonework, street furniture and road markings. Material nodes control soot, water, repairs and reflections. The browser uses a simplified, offline WebGL export of the same city.

The T39 snapshot has 5,141,440 stored mesh polygons, or 10,730,551 when shared meshes are counted at every placement. This pass focuses on the taxi bay, bus stop and traffic line on College Green. See [the three street-level camera checks](CHECKS.md).

This is a work in progress. Façades and street furniture combine observations from different dates. The crowd and traffic are static. Interiors, peripheral blocks, side-street navigation and the road markings farther uphill remain incomplete.

© [OpenStreetMap contributors](https://www.openstreetmap.org/copyright) · [ODbL 1.0](https://opendatacommons.org/licenses/odbl/1-0/). Contains Environment Agency information © Environment Agency copyright and/or database right 2022, [OGL v3.0](https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/). Materials and sky by [Poly Haven](https://polyhaven.com/) under CC0. [Full credits and licensing notes](NOTICE.md).
