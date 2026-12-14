# Techspeed Farroupilha

<img src="source/track/ui/logo.png" alt="Techspeed, kart equipment" width="300">

The kart track of the Farroupilha Kart Clube, in Farroupilha, Brazil, being made with the Top Race Editor for Assetto
Corsa and BeamNG.drive, on the real ground's heights, as Techspeed Tarumã and Techspeed Velopark are.

**Not released yet.** The track has its roads, kerbs, two layouts, the paddock, the woods and the city's streets round
it; its far land and banners are still to come (see the [TODO](TODO.md)). Once it is released, it will be on
[GitHub's releases](https://github.com/albertowd/techspeed-farroupilha/releases).

## Layouts

| Layout | Length | Grid |
|---|---|---|
| Long | 892 m, the whole track, clockwise | 34 karts in two columns down the start straight |
| Short | 481 m, the outer loop, clockwise | 34 karts in two columns down the start straight |

## Download

When it is released, from [GitHub's releases](https://github.com/albertowd/techspeed-farroupilha/releases):

- `techspeed_farroupilha_ac.7z` for Assetto Corsa;
- `techspeed_farroupilha_beamng.zip` for BeamNG.drive.

They will have the same names in every version, so a new download replaces the old one. See the
[changelog](CHANGELOG.md) for what is new in each version.

## Installing

### Assetto Corsa

Unpack the 7z and copy its `techspeed_farroupilha` folder into `assettocorsa/content/tracks`. When updating, delete the
old folder first rather than unpacking over it.

Custom Shaders Patch is recommended. It adds the grass, rain effects and night lights. The track still loads without it,
but those features are missing.

Servers need this same version of the track.

### BeamNG.drive

Drop the zip in BeamNG's `mods` folder as it is, without unzipping it.

## Track map

Every road and kerb of the track by name (`NEW 2` is the road `1ROAD_NEW_2`, and `NEW_2.3` is its kerb number 3), to
point at one when reporting a problem. North is up.

[![Track map](docs/track_map.png)](docs/track_map.png)

## Objects map

What stands round the track, by the name the editor gives it: the buildings (`JUDGES_1`, `OFFICE_1`), the pit garages
(`PIT_TERRACE_`), the tyre walls (`TYRES_`), the light poles (`POLE_`) and the fences (`FENCE_`). Grass and trees are
background colours.

[![Objects map](docs/objects_map.png)](docs/objects_map.png)

## Credits

Asphalt: ["Aerial Asphalt 01"](https://polyhaven.com/a/aerial_asphalt_01) by Rob Tuytel, and concrete pavers:
["Brick Pavement 03"](https://polyhaven.com/a/brick_pavement_03) by Charlotte Baglioni, both from Poly Haven, licensed
under [CC0](https://creativecommons.org/publicdomain/zero/1.0/). The ground's grass, dirt and mud up close and the
trees' leaves and bark: scans from [ambientCG](https://ambientcg.com) and [Poly Haven](https://polyhaven.com), also CC0.

Barrier tyre: ["Tire"](https://sketchfab.com/3d-models/tire-44168cfdb8044ea8b242c1734d9cb3f9) by
[TahirNilin](https://sketchfab.com/TahirNilin), licensed under [CC Attribution 4.0](http://creativecommons.org/licenses/by/4.0/).
Changes made to the model: reduced to fewer sides with hidden faces removed, rescaled, textures reduced in size, and the
colour texture cleaned of dirt and stains.

The city's streets round the track: [OpenStreetMap](https://www.openstreetmap.org/copyright), (c) OpenStreetMap
contributors, under the Open Database License.

Ground heights: Google's Elevation API, and the track's own measured from a drone's video. The editor's map in this
repository (`source/textures/satellite.jpg`), and the ground's covers made over it
(`source/textures/ground_covers.png`): Google's satellite imagery, (c) Google and its providers.

## Contributing

The track is edited and built with the [Top Race Editor](https://github.com/albertowd/top-race-editor), which makes every
game's files from its sources. How the sources are laid out, the tools beside them and how a release is made: see
[CONTRIBUTING.md](CONTRIBUTING.md).
