# What was checked · V2 T41q2

### One street, six control views

The control set covers the junction at Great George Street, the Wills tower, the approach from College Green and three shopfront views. The vehicles remain in the scene. The three views below show the street-level framing at frames 32–34.

| 32 · East terrace | 33 · Music shop | 34 · Unity Street |
| --- | --- | --- |
| ![East terrace](gallery/east-terrace.jpg) | ![Blue arches and the music shop](gallery/music-shop.jpg) | ![Corner shop on Unity Street](gallery/unity-street.jpg) |

### Queen’s Road and the university

![A street-level view of the staircase and terrace at Browns](gallery/browns-terrace.jpg)

Browns occupies the former museum and library on Queen’s Road. Its final review used 33 matched views of the saved scene. An independent visual review of 14 pairs favoured this revision in 12 and found two ties. The review compared the appearance of the exteriors. It did not assess survey accuracy.

The following are selected results from 14 diagnostics on the saved Blender scene. Each test covers a specific set of surfaces and routes.

| Test | Result |
| --- | --- |
| Browns stairs, threshold, roof and terrace | 35,063 samples plus 3,058 detail checks, no exceptions |
| University Road gateways, masonry and roof | 26,724 samples, no exceptions |
| Woodland Road 43 and University Walk 1 | 28,320 samples, no exceptions |
| Steps between Park Row and Woodland Road | 62 steps, maximum tread difference 4.5 mm, 8,280 clearance samples with no obstructions |
| Woodland entrances | 274 treads across 15 flights, 7,398 samples with no missing tread tops |
| Park Street paving | 22,026 stones, 174,300 sample hits with no missing, low or proud surfaces in the test |
| Folk House passage | 1,083 cross-sections, no obstruction or floor failures |
| Markings on the road | 123,818 triangles in 56 groups, no support gaps or inverted faces |

### Reproducing the release

A fresh build from the public inputs reproduced the stored vertex coordinates, topology, face material assignments, object placements, camera settings covered by the test, timeline markers and packed image and font bytes. The main scene has **19,950 objects**. The file contains **3,532 meshes**, **35,807,686 stored polygons**, **28 packed images** and **7 packed fonts**.

Run `python rebuild.py --reuse --check` as described in [BUILD.md](BUILD.md). The SHA-256 of the resulting `checks/v2-t41q2-geometry.json` on the release system was

```text
992342710f38e0fad47dcf4f8061e1a57831c548aff423054a5e696e5c75f7df
```

[geometry.py](geometry.py) defines the fields included in this comparison. Different platforms or Blender versions may change numerical results. The portable copy uses relative resource paths and includes the distribution notices. To check the bytes of the actual download, use the separate [SHA256SUMS.txt](https://github.com/RyanLZ1234/Bristol-After-the-Rain/releases/download/v2-t41q2/SHA256SUMS.txt) from the release.

The measurements describe internal consistency of the model. Some rear walls, roof fittings, planting and street furniture are inferred. See [data coverage](DATA.md) and [credits](NOTICE.md).
