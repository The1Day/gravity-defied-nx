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

Accordingly:

- These game materials are **not relicensed under GPL-2.0** by this project.
- This repository does not claim ownership of them or claim that Codebrew Software authorized this port or redistribution.
- The presence of these files in the upstream repository or in an earlier Vita project is not, by itself, evidence of permission for redistribution.
- The current NRO embeds these files. Do not treat the successful CI build as confirmation that a public binary containing them is authorized for distribution.

The rights status of each original game asset remains to be independently established. A binary release containing these materials requires an appropriate rights basis; otherwise, the project must move to a model in which users supply their own game data.

## Project-provided icon

`patches/icon.jpg` is a project-provided Nintendo Switch application icon. It is not one of the upstream game assets listed above and does not grant rights to original Gravity Defied artwork.

## License separation

- Program code and Switch modifications: GNU GPL, version 2 — see [LICENSE.md](LICENSE.md).
- Open Sans font: Apache License, Version 2.0 — see [LICENSES/Apache-2.0.txt](LICENSES/Apache-2.0.txt).
- Original Gravity Defied game materials: rights are not established by either of the above licenses.

This inventory is a technical provenance audit, not a legal opinion or a representation that all third-party redistribution permissions have been obtained.
