# Contributing to Techspeed Farroupilha

How the track is made, for anyone changing it. Playing it? See the [README](README.md).

The track is made from its sources in [source/](source), its layouts in [source/track](source/track); its
[README](source/track/README.md) is the one that ships with it. The [Top Race Editor](https://github.com/albertowd/top-race-editor)
edits the track and builds every game from the sources, Assetto Corsa, BeamNG.drive and rFactor 2, and `release.ps1`
makes a release with it (see [Making a release](#making-a-release)). The project is laid out as Techspeed Tarumã's and
Techspeed Velopark's, its sibling tracks, and its tools are theirs, made to fit Farroupilha's names.

What changed in each version is in the [CHANGELOG](CHANGELOG.md): note each change under the next version's section at
its top, one line per change, written for the players: what they will see or feel, not how it was made. What is still to
be done is in the [TODO](TODO.md), in the same format: move an item to the changelog when it is done.

The track's data is in the editor's format, the same for every game: the editor's
[TRACK_FORMAT.md](https://github.com/albertowd/top-race-editor/blob/main/TRACK_FORMAT.md) describes it, as the editor
reads and writes it. Farroupilha's roads are drawn in the editor from the start, each one curve with its widths, lines and
kerbs.

## What is here

| Path | What it is |
|---|---|
| `tools/reference/track.json` | The editor's track file: the roads, layouts, objects and terrain. Each layout's TV cameras are there too, placed with the editor's **Place** (Grid, timing & lines) from the Assetto Corsa build, and the build writes them for each game. |
| `tools/reference/elevation/location.json` | Where the track is: its origin on the start line, at 29°12'24.2"S 51°20'59.6"W (-29.206716, -51.349896), x west, z north. |
| `tools/reference/elevation/heights_*.json` | The ground's heights over the area round the origin, as the editor's new-track wizard fetched them. |
| `tools/reference/surroundings/picture.jpg` | The satellite picture of the area, north up. |
| `tools/reference/surroundings/osm_*.json` | OpenStreetMap's buildings over the same area; `osm_roads_*.json`, its streets and paths, which the track's `1ROAD_STREET_` and `1ROAD_PATH_` roads follow. |
| `tools/reference/terrain/` | The terrain made from them: the heights filtered of trees and roofs, and its layers. Its edits (`terrain.json`) lay over them `measured.npz`, the club's ground measured from the drone's video (metres to add, 1 m apart), then level the paddock, the street on the hill, the judges' ledge, the pit entry and the pit exit, and last `bank_north_straights.npz` shapes the grass between the two north straights as in the videos: up at the higher one's level as far as the tyre wall, down right behind it, then flat to the lower one (whose banking pulled it all down with it); and `tyre_walls.npz` evens the ground under and beside every tyre wall, nothing on the roads (made for the walls where they stand now: one moved to rough ground needs it again). |
| `tools/reference/video/` | Onboard laps for reference, kept locally only (see its README). |
| `tools/reference/photos/` | The photo the grass pavers' picture is made from, kept locally only: it carries the place it was taken at. |
| `source/textures/satellite.jpg` | The editor's map: the middle 1 km of the picture. |
| `source/materials.json`, `source/textures/` | The track's own materials and their pictures, over the editor's library: the asphalt, the pavers, the concrete, the kerbs and the painted lines (Techspeed Tarumã's, the asphalt made greyer and cracked and the kerbs' paint cleaner after the videos), the barrier tyres gone grey, and the ground's and the far land's, which the build paints. |
| `source/textures/ground_covers.png` | The map retouched by hand, the club's lawn and its bare earth painted clear of shadows: where the build reads what is grass and what is earth (the track file's `ground.covers`). Only the generated ground uses it; the editor shows the map. |
| `source/surfaces.json`, `source/lights.json` | What each kind of ground is like to drive on, and the track's own lights: as Techspeed Tarumã's. |
| `source/track/` | The rest of the track as it ships in Assetto Corsa: layouts, ui, the Custom Shaders Patch's own settings and README. The build copies it into the track. |
| `docs/` | The README's renders in `renders` and its screenshots from the games in `screens` (used on the overtake.gg page too), the repository's picture on GitHub in `social_preview.jpg`, and the track and objects maps. |
| `overtake/OVERTAKE.md` | The overtake.gg description, to paste into its page. |
| `tools/` | The tools beside the editor: the maps, the far land, the logos, the README's renders and the social preview. See [The tools](#the-tools). |
| `video/` | The race video's settings (`race.toml`) and the camera app the recorder puts in Assetto Corsa. See [The race video](#the-race-video). |
| `.github/workflows/` | The Release action: lints the tools, then builds Assetto Corsa and BeamNG.drive with a release of the editor. |
| `pyproject.toml`, `.pre-commit-config.yaml` | The tools' lint, Ruff, and the hook that runs it before every commit. See [Linting and SonarQube](#linting-and-sonarqube). |
| `docker-compose.yml`, `sonar-project.properties` | A SonarQube server on this machine, to scan the tools' code. |

## How the track was started

The editor's new-track wizard (**New Track**, the globe in its toolbar) made `tools/reference` and
`source/textures/satellite.jpg`, as it made Techspeed Tarumã's, with:

| | |
|---|---|
| Place | -29.206716, -51.349896: the start line, the track's origin |
| Area | 2000 by 2000 m |
| Picture | Google, 0.25 m a pixel (zoom 20) |
| Heights | Google Elevation, 10 m apart; the track and what is round it, the drone's video of 2022 (`tools/reference/video`) |
| Buildings | OpenStreetMap's |
| Map | 1000 m square |
| Name | Techspeed Farroupilha |

The wizard makes a track only in an empty folder, so it was made in one of its own and its `tools/reference` and
`source/textures/satellite.jpg` copied here.

## Opening it

```sh
npm run desktop -- --project "D:/projects/techspeed-farroupilha"
```

from the editor's folder, or pick it from the track's name at the top left of the editor.

## Building

The editor builds the track: its Build dialog, or from the command line with no window, as `release.ps1` and the Release
action do:

```
"Top Race Editor.exe" --build --project <this folder> --games ac,beamng [--install] [--install-beamng] [--all]
```

(from the editor's project, `npm run build-track -- --project <this folder> ...`). It makes `track/models` from the
sources, then each game's build in `build/ac` and `build/beamng`, and the archives in `build/dist`. `--install` puts the
track in Assetto Corsa, `--install-beamng` the BeamNG.drive archive in its mods. rFactor 2 is left out of the release
until it is tested: `--games ac,beamng,rf2` still builds it, in `build/rf2`, to test it.

A track builds only once every layout is whole: its racing lines, grid, pits, timing and hotlap start.

## The tools

Most read the Assetto Corsa build in `build/ac`, so build the track first. They need Python 3.13 and the packages in
`tools/requirements.txt`:

```
py -3.13 -m venv .venv
.venv/Scripts/python -m pip install -r tools/requirements.txt
```

| Tool | What it does |
|---|---|
| `python tools/track_map.py` | Draws `docs/track_map.png`: every road and kerb by name, to point at one when talking about a change. Roads are the `1ROAD_` meshes of `track.kn5` (`NEW 2` is `1ROAD_NEW_2`); kerbs the `1KERB_KERB_` meshes of `track_kerbs.kn5`, by their road and number (`NEW_2.3` is `1KERB_KERB_E_NEW_2_3`). |
| `python tools/objects_map.py` | Draws `docs/objects_map.png`: what stands round the track, each object by its name in the editor (`JUDGES_1`, `TYRES_3`, `POLE_2`); trees and grass as background colours. Both are drawn north up, as the track lies on the ground (`tools/compass.py`, which every picture of the track from above shares). |
| `python tools/ac_map.py` | Draws the map Assetto Corsa shows in its track map app, for each layout, into `source/track/<layout>` (`map.png` and `data/map.ini`), from the layout's fast and pit lines and its timing gates in `track.json`. Run it again when one of those changes, then build. It needs no build. |
| `python tools/far_land.py heights\|google\|esri ...` | Fetches the far land's heights (Google Elevation) or a photo of it (Google's satellite, Esri World Imagery) over a square round the origin, as the editor's terrain reads them; Google's need a Google Maps API key in `GOOGLE_API_KEY`. Its docstring has the commands that fetched Tarumã's, as an example. |
| `python tools/plant_woods.py [--dry] [--picture out.jpg]` | Plants the woods where the satellite picture has them, out to 350 m from the track's roads, off the roads, the streets, the objects and the buildings, into `track.json`'s `trees`; the trees already there stay, so running it again only fills gaps. `--dry` plants nothing, `--picture` draws them over the picture to check. |
| `python tools/techspeed_brand.py` | Writes the Techspeed logos in `source/track/ui` (`icon.png`, `logo.png`); `banner <name> ...` draws a banner's lettering. |
| `python tools/pit_name.py` | Draws the name along the pit building's front (Kartódromo Municipal de Farroupilha, its bars and the club's badge, as the 2018 and 2022 videos have them) into `source/textures/models/ClubFasciaName.png`: the track's own picture of the plain sheet on the editor's `pit_stalls_middle`. |
| `python tools/pole_picture.py` | Draws the light poles' grey concrete (as the 2025 and 2026 videos have them) into `source/textures/models/ClubPole.png`: the track's own picture of the pole on the editor's light poles, which are brown wood there. |
| `python tools/paver_picture.py ../top-race-editor/models/library/textures [../techspeed-velopark]` | Makes the grass pavers behind the kerbs, `source/textures/KerbPavers.png` and its bumps `KerbPavers_nm.png`, from a photo of real ones (`tools/reference/photos`): its lattice straightened, its light evened, its blocks laid side by side so the picture goes round. The track's own over the editor's drawn ones; written to each other track named too, as Techspeed Velopark has the same. Also `GrassPavers.png` and `GrassPavers_nm.png`, the pavers without their concrete edge, for the paved patch inside the hairpin. |
| `python tools/social_preview.py <picture> [--x 0.5]` | Makes `docs/social_preview.jpg`, the repository's picture on GitHub (1280 by 640), from a render or a screenshot of the track (`docs/renders/1-overview.jpg` for now): cut to it, with the Techspeed badge and the club's name across its foot. |
| `python tools/race_video.py` | Films the track's race video in Assetto Corsa and cuts it together: see [The race video](#the-race-video). |
| `node tools/readme_renders/render.mjs` | Renders `docs/renders` again with the editor's own renderer, in its Electron, with the editor beside this repository (`../top-race-editor`, its packages installed): the whole circuit, the grid and the paddock, from the first layout of `track.json` (or the one `MAIN_LAYOUT` names). |

`tools/kn5io.py` reads the build's kn5 models for the maps. The tools are Techspeed Tarumã's (and, before it, Techspeed
Velopark's), made to fit Farroupilha's names; `plant_woods.py` reads the terrain's settings from `tools/reference/terrain`
and measures the woods' reach from the track's roads, not the city's streets. The ones made for Tarumã's own place (its
podium, its ambulance) are not here: a tool of Farroupilha's own goes in `tools/` when it is needed.

The trees, the pines and the buildings are the editor's (its `npm run model:trees`, `npm run model:scenery` and, for the
club's own, `npm run model:club`), their materials, pictures and light series in the editor's library
(`models/library`), which lies under this track's `source/materials.json`, `source/textures` and `source/lights.json`:
what the track has of its own wins. A picture in `source/textures/models` takes the place of an editor's model's own
picture of the same name, in every game (Techspeed Tarumã's banner and backdrop are such pictures).

## The race video

A video of about two minutes for the track's page: a grid of 10 karts racing from the afternoon into the night, filmed in
Assetto Corsa in 4K HDR at 60 frames per second, with the track's name and version over the start.
`python tools/race_video.py` makes all of it, in four steps that also run on their own (`plan`, `record`, `compose`, `check`):

- `video/race.toml` is what is the track's own: the kart and how many race, the words over the film, the hours, and where
  the cameras stand along the lap. `plan` draws them on the lap, `build/video/race/plan.png`.
- `record` films every shot in one race, with OBS (about 8 minutes: leave the computer alone), then draws a sheet of
  them, `build/video/race/takes/<take>.jpg`. `--only late,night` films just those again. It names any shot
  that was too much for the graphics card (a low sun over many trees): film that one again a step lower,
  `record --only dusk --dlss 0.5`.
- Look at the sheet. `build/video/race/edit.toml` says which take of each shot is used, and which part of it: change it
  where a kart comes late or a post is in the way, then run `compose` again.
- `check` prints the film's length, loudness and any repeated frames, and draws a sheet of it, `film.jpg`.

It needs the Techspeed Kart repository beside this one (`../techspeed-kart`, or `KART_REPO`: its tools drive OBS and the
game), the track and the kart installed in Assetto Corsa with Custom Shaders Patch, and OBS open with its WebSocket server
on and a scene showing the whole 4K HDR screen. The game's and OBS's settings are put back after. The version in the
film is the changelog's newest: film it after building and installing the release. The script is the same in every
Techspeed track and Guaporé Kartodrome: a change to it goes into all four.

## Linting and SonarQube

The tools' Python is linted with [Ruff](https://docs.astral.sh/ruff/), set up in `pyproject.toml` as in Techspeed
Kart: pyflakes, pycodestyle and bugbear (unused and shadowed names, repeated dict keys, mutable defaults, `zip()` always
given `strict=`), with a few of pylint's checks as Ruff runs them: pylint's errors, `open()` in text mode always given
`encoding=` (Windows otherwise writes its ANSI code page), `subprocess.run` always given `check=`, and names unpacked but
unused marked with a leading `_`. Lines are 120 columns and may run to 140.

Ruff runs before every commit, and a commit with findings stops; set it up once per clone:

```
.venv/Scripts/python -m pip install -r tools/requirements-dev.txt
.venv/Scripts/pre-commit install    # the hook (.pre-commit-config.yaml), beside Git LFS's own
.venv/Scripts/ruff check            # by hand, any time; --fix for what it can mend itself
```

On GitHub it runs as the first job of the Release action: with findings, nothing is built or published. Ruff's version
is pinned in three places that must agree: `tools/requirements-dev.txt`, `.pre-commit-config.yaml` and
`docker-compose.yml`.

`docker-compose.yml` runs a [SonarQube](https://www.sonarsource.com/products/sonarqube/) Community Build on this
machine (http://localhost:9003, with a Postgres for its data; port 9003 so it can run beside Techspeed Kart's on 9000,
Techspeed Tarumã's on 9001 and Techspeed Velopark's on 9002), for a deeper scan of the tools' Python, the README renders'
JavaScript and TypeScript and the workflows, with Ruff's findings alongside SonarQube's own (`sonar-project.properties`):

```
docker compose up -d --wait           # the server (the first start takes a minute or two)
docker compose run --rm scanner       # Ruff's report into build/sonar, then the scan (about a minute)
docker compose down                   # stop it; the results stay in the volumes (down -v deletes them)
```

The scanner needs a token: log in as admin (admin the first time; it asks for a new password), create one under
My Account, Security (Global Analysis Token), and put it in a `.env` file beside `docker-compose.yml` as
`SONAR_TOKEN=<token>` (`.env` is ignored by Git). The scanner sees `tools/` and `.github/` only, `tools/reference`
covered by an empty folder (it is gigabytes of data, not code), and not `.git`, so SonarQube shows no blame
(`sonar.scm.disabled`).

## Making a release

Every release follows the rules in steps 1, 3 and 4; don't tag until they all hold.

1. **Consolidate the changelog.** The `## Unreleased` section at the top of [CHANGELOG.md](CHANGELOG.md) becomes
   `## <version>`, the version being released; the release stops without it, and the Release action uses it as the
   release notes. Only finished work goes in: what is half done or doesn't work yet goes back to `TODO.md`, not
   into the release notes. One line per change, written for the players, each said once (a fix to
   something new in the same release is not a line of its own).
   Each line short and plain, within 160 columns: what the players see or feel, not how it was made.
2. Run `.\release.ps1 -Version <version>`. It sets the version in the track's README, layout files and Custom Shaders
   Patch config in `source/track`, builds Assetto Corsa and BeamNG.drive from the sources with the editor, and
   packs `build\dist\techspeed_farroupilha_ac.7z` and `build\dist\techspeed_farroupilha_beamng.zip` (rFactor 2 is left
   out until it is tested).
   Add `-Install` to install the track in Assetto Corsa and BeamNG.drive too, `-SkipBuild` to only set the version, or `-DryRun` to see
   what it would change.
3. **Bring every picture up to date** from that build, and look at each one: they must show the track as it ships.
   `node tools/readme_renders/render.mjs` renders `docs/renders`, `python tools/track_map.py` and
   `python tools/objects_map.py` draw the maps, and `python tools/techspeed_brand.py` writes the logos in
   `source/track/ui`; the layouts' previews and outlines come from the editor's build. `docs/social_preview.jpg` (the
   repository's picture on GitHub) comes from the overview render: `python tools/social_preview.py
   docs/renders/1-overview.jpg` makes it again. Upload the new social preview to GitHub (Settings, Social preview) and
   the new renders to overtake.gg. The screenshots in `docs/screens` are taken in the games with the
   new version installed, the same views in both, with HDR off in both (a screenshot of an HDR picture comes out burnt
   or pale); Assetto Corsa's night ones are brightened a little afterwards.
4. **Revise every document.** Read `README.md`, `CONTRIBUTING.md`, `TODO.md`, the track's own
   `source/track/README.md` and `overtake/OVERTAKE.md` (its `Version:` line too; written for the first release, as
   Techspeed Tarumã's) through against the release and fix what is stale: layouts, features, figures, file names,
   install steps, known issues. A finished `TODO.md` item goes into the changelog.
5. Commit, then tag and push the tag:

   ```
   git tag v<version>
   git push origin main v<version>
   ```

The Release action builds the archives from the sources with a release of the editor (the workflow's
`EDITOR_VERSION`), on a Windows runner, and attaches them to a GitHub release, with the version's changelog section as its
notes. The tag's commit must be on `main`.
