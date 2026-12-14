# Checking the street at eye level

The three views below are Cycles renders of the same T39 scene with all vehicles in place. The screen test casts 55,125 rays in each view and checks the central 60% of the width and height separately. Hits beyond 80 m are excluded.

| Frame | Vehicle hits in full view | In central area |
| --- | --- | --- |
| 32 · East terrace | 0 | 0 |
| 33 · Music shop | 0 | 0 |
| 34 · Unity Street | 47 | 0 |

At frame 34 two distant cars remain between 2.2% and 5.1% of the frame width from the left edge. The nearest detected surface is 68.56 m from the camera.

![East-side shopfronts](gallery/east-terrace.jpg)
![Music shop and entrance](gallery/music-shop.jpg)
![Corner return at Unity Street](gallery/unity-street.jpg)

### Ground and geometry

The T39 control run found 581 ground contacts in each of three longitudinal tracks. It detected no obstacles along the tested eye-level paths and no drift in the 581 travel frames. The checks cover the sampled routes.

The College Green inlays were clipped to the underlying road triangles. Tests over 10,287 triangles found no unsupported or inverted centroids. Of 70 samples used to fit the paint to the long-lens view, 69 projected within three pixels of the expected colour region. This tests alignment to the calibration image and does not quantify independent map accuracy.

A clean build with the filtered city cache reproduced the stored vertex coordinates, face topology, per-face material assignments and object transforms of the working model. The packed bytes of all 14 images and seven fonts matched. The file paths, browser defaults and documentation in the portable copy differ intentionally.

Reproduce the diagnostics with [the build script](BUILD.md). For attribution and limitations, see [NOTICE.md](NOTICE.md).
