# Third-party notices and asset inventory

Audit date: 2026-12-08

This document records third-party materials found in the pinned upstream source used by Gravity Defied NX. It does not change the license of the program code and does not grant rights beyond the licenses or permissions identified below.

## Source snapshot examined

- Upstream project: [LokiDSx/Gravity-Defied-Vita](https://github.com/LokiDSx/Gravity-Defied-Vita)
- Pinned revision: `6634a15026dd17af7152fb1111cfdad9bd36cb84`
- Upstream directory: `upstream/assets/`
- Build integration: `cmrc_add_resource_library(GravityDefiedAssets ...)` in `CMakeLists.txt`

The current CMake target embeds all 12 files listed below into the NRO.

## Open Sans font — Apache-2.0

File: `upstream/assets/FontSansSerif.ttf` (217,360 bytes)

The TrueType name table identifies the font as **Open Sans Regular**, version 1.10. Its embedded metadata contains:

- Digitized data copyright © 2010–2011, Google Corporation.
- Trademark notice: Open Sans is a trademark of Google and may be registered in certain jurisdictions.
- Manufacturer metadata: Ascender Corporation.
- License metadata: Apache License, Version 2.0.
- License URL: https://www.apache.org/licenses/LICENSE-2.0

A copy of the Apache License, Version 2.0, is provided at [LICENSES/Apache-2.0.txt](LICENSES/Apache-2.0.txt). The font file is included unmodified in the pinned upstream snapshot. Preserve its embedded metadata when redistributing it.

## Original Gravity Defied game materials — separate rights status

The following 11 files are included in the upstream asset directory and embedded in the current NRO. Their names and visual contents identify them as original game graphics or game data associated with Gravity Defied:

| File | Size (bytes) | Observed content / role |
|---|---:|---|
| `bluearm.png` | 450 | Rider arm sprite |
| `bluebody.png` | 638 | Rider body sprite |
| `blueleg.png` | 611 | Rider leg sprite |
| `engine.png` | 2,574 | Motorcycle engine / component sprites |
| `fender.png` | 1,353 | Motorcycle fender sprites |
| `helmet.png` | 1,091 | Rider helmet sprites |
| `logo.png` | 866 | Codebrew Software logo |
| `raster.png` | 118 | Repeating raster / background texture |
| `splash.png` | 1,200 | Gravity Defied Trial Racing splash artwork |
| `sprites.png` | 1,684 | Game sprite sheet and interface graphics |
| `levels.mrg` | 5,123 | Track / level data; contains original track names |

The upstream README identifies Codebrew Software as the original game's developer and states that rights to the original game, its name, logotype and brand belong to Codebrew Software. The pinned upstream snapshot contains no separate asset license or permission notice for these 11 files.

Project distribution approach:

- The project includes and distributes these original game materials as supplied in the pinned upstream snapshot, together with the port.
- Source attribution and this inventory are kept with the project; preserve the original files and their embedded notices when redistributing them.
- These game materials are **not relicensed under GPL-2.0** by this project. The GPL-2.0 license in this repository applies to the program code, not automatically to the original game assets.
- This project does not claim ownership of the assets, claim that Codebrew Software endorsed the port, or represent this notice as a separate license or authorization from the rights holders.

The pinned upstream snapshot does not establish a separate redistribution license for the 11 original game assets. The decision to include them with this project is documented for transparency; attribution and notices do not themselves create permission or transfer copyright.

## Other binary/media files in the upstream submodule

The pinned Vita submodule also contains the following non-code files outside `assets/`. They are fetched when the submodule is initialized recursively, but the current Switch `CMakeLists.txt` does not package them into the NRO.

| File | Size (bytes) | Observed content / role |
|---|---:|---|
| `sce_sys/icon0.png` | 5,009 | Gravity Defied Vita application icon |
| `sce_sys/livearea/contents/bg.png` | 133,029 | Gravity Defied promotional / LiveArea background artwork |
| `sce_sys/livearea/contents/startup.png` | 3,553 | Vita LiveArea startup graphic |
| `screens/2026-10-21-132402.png` | 19,977 | In-game screenshot |
| `screens/2026-10-21-132410.png` | 22,065 | In-game screenshot |
| `screens/bg.png` | 133,029 | Copy of the LiveArea background artwork |
| `screens/demo1.gif` | 5,124,786 | Gameplay demonstration capture |
| `winres/icon.ico` | 53,885 | Windows application icon resource |

These files are not part of the current NRO asset bundle, but they remain present in the external upstream submodule checkout. The pinned upstream snapshot does not provide a separate license statement for this media set. Treat the screenshots, promotional artwork and platform icons as third-party materials; do not assume the GPL-2.0 code license covers them.

## Project-provided icon

`patches/icon.jpg` is a project-provided Nintendo Switch application icon. It is not one of the upstream game assets listed above and does not grant rights to original Gravity Defied artwork.

## License separation

- Program code and Switch modifications: GNU GPL, version 2 — see [LICENSE.md](LICENSE.md).
- Open Sans font: Apache License, Version 2.0 — see [LICENSES/Apache-2.0.txt](LICENSES/Apache-2.0.txt).
- Original Gravity Defied game materials: rights are not established by either of the above licenses.

This inventory is a technical provenance audit, not a legal opinion or a representation that all third-party redistribution permissions have been obtained.
