# Spatial data

The scene is measured in metres in the British National Grid (EPSG:27700). Subtract 358500 from easting and 173000 from northing. Heights use AOD. Unity Street is station 0. Positive chainage runs uphill towards Wills. Positive lateral offset is on the right when facing uphill.

| File | Contents |
| --- | --- |
| city.json | Projected OSM footprints, roads, surfaces, vegetation and both longitudinal profiles. The snapshot keeps geometry and selected attributes, excluding contributor histories and business contact fields. |
| terrace_ids.txt and terrace_plan.py | Main terrace selection, frontage edges and parameters. |
| sl_positions.json | Street fixture positions used by the layout pass. |
| ground.npy | Smoothed local height field from EA LiDAR. |
| land.npz and kerbs.json | Triangulated road, pavements, bridge and other terrain classes with kerb paths. |
| horizons.npz | Lower-detail distant terrain and silhouettes. |
| precinct/ | Processed terrain, street profiles, building parts, roofs, vegetation and fitted paving catalogues for the expanded street and university district. |
| maps and fonts | Material sources and typefaces, each with credits in [NOTICE.md](NOTICE.md). |

The original street extract covers approximately 2.6115° W to 2.5920° W and 51.449° N to 51.461° N. The processed geometry and OSM-derived data here are available under [ODbL 1.0](https://opendatacommons.org/licenses/odbl/1-0/), © [OpenStreetMap contributors](https://www.openstreetmap.org/copyright). The processed terrain contains Environment Agency information © Environment Agency copyright and/or database right 2022 under the [Open Government Licence v3.0](https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/).

The 1 m EA inputs cover E357520–359220, N172220–173820. The distant grid was sampled over E355000–362000, N169000–176000. The digital terrain model can fall below bridges. The street has its own raised surface and the road inlays are clipped to its triangles. Building heights include estimates from the surface model. Canopies, rooftop services and acquisition dates affect comparisons.

These are build inputs. They let you reproduce the scene offline without regenerating the GIS preprocessing or acquiring the original raw survey files. The visual study combines dates. It is unsuitable for surveying, navigation, traffic engineering or accessibility decisions.

For changes to the inputs, review their origin and redistribution terms and regenerate the relevant SHA-256 entries after checking the replacement data.
