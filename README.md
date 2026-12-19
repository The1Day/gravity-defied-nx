# Gravity Defied NX

Unofficial Nintendo Switch homebrew port of **Gravity Defied**, based on the C++/SDL2 implementation and the PlayStation Vita adaptation.

> **Status:** the Switch NRO builds successfully in GitHub Actions. The game has been launched and tested on Nintendo Switch hardware; gameplay works and controller input has been verified. Broader hardware / firmware compatibility and save persistence may still need additional testing.

## Upstream projects

- [Gravity Defied C++](https://github.com/rgimad/gravity_defied_cpp) — C++/SDL2 implementation.
- [Gravity Defied Vita](https://github.com/LokiDSx/Gravity-Defied-Vita) — source baseline, pinned as the `upstream/` Git submodule.

The upstream source revision is recorded in [UPSTREAM.md](UPSTREAM.md).

## Build for Nintendo Switch

### Requirements

- devkitPro / devkitA64
- Nintendo Switch development tools and libnx
- SDL2, SDL2_image and SDL2_ttf Switch portlibs
- CMake and Ninja

Install the Switch packages in the devkitPro environment:

```sh
dkp-pacman -Syu
dkp-pacman -S --needed switch-dev switch-sdl2 switch-sdl2_image switch-sdl2_ttf
```

### Clone and build

Clone the repository with its upstream submodule:

```sh
git clone --recurse-submodules https://github.com/The1Day/gravity-defied-nx.git
cd gravity-defied-nx
```

In a devkitPro shell:

```sh
. /opt/devkitpro/switchvars.sh
python3 tools/apply_switch_patch.py
aarch64-none-elf-cmake -S . -B build -G Ninja -DSWITCH=ON -DCMAKE_BUILD_TYPE=Release
cmake --build build --parallel
```

The resulting NRO is:

```
build/gravity-defied-nx.nro
```

The Switch adaptation is maintained in `tools/apply_switch_patch.py`, which is the single source of truth for platform changes. It also adds dated change notices to every modified upstream source file, while retaining the original upstream notices. Do not use a separate patch file. If you need to re-run the script, reset the submodule first:

```sh
git -C upstream reset --hard
python3 tools/apply_switch_patch.py
```

GitHub Actions runs the same Switch build and uploads the NRO as a workflow artifact.

## Installation

Copy `gravity-defied-nx.nro` to your homebrew launcher location on the SD card. The application stores save data under:

```
sdmc:/switch/gravity-defied-nx
```

For Sphaira Forwarder, use the NRO built with its embedded NACP metadata and icon.

## Current status and limitations

- [x] Nintendo Switch cross-build with devkitA64.
- [x] NRO packaging with NACP metadata and the repository icon at `patches/icon.jpg`.
- [x] GitHub Actions build and artifact upload.
- [x] Launch and gameplay verified on Nintendo Switch hardware.
- [x] Controller input tested on hardware.
- [ ] Verify save persistence and test additional controller / firmware combinations.

## License and third-party materials

### Program code

The program code in this repository, including the Nintendo Switch adaptation, is distributed under the **GNU General Public License, version 2 (GPL-2.0)**, following the upstream licensing model. See [LICENSE.md](LICENSE.md) for the complete license text. Upstream copyright and license notices must be preserved; Switch modifications carry dated change notices.

### Original game assets

**Gravity Defied** is an original game by Codebrew Software. Original game assets—such as graphics, fonts, level data, logos and other game-specific materials—remain the property of their respective rights holders. They are not relicensed by this repository's GPL-2.0 code license. Project attribution and this notice do not grant permission to redistribute those materials.

The current build includes the original game resources from the pinned upstream `assets/` directory, and the project distributes them alongside the port with source attribution and third-party notices. These assets remain separate from the GPL-2.0 program-code license and are not relicensed by this repository. Their rights remain with their respective holders; inclusion and attribution do not imply ownership, endorsement, or a separate grant of rights. See [UPSTREAM.md](UPSTREAM.md) and [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md) for provenance, inventory and notices.

This is an independent, unofficial homebrew project. It is not affiliated with, endorsed by, or sponsored by Codebrew Software.

## Authors and credits

### C++ / SDL2 implementation
- [rgimad](https://github.com/rgimad) — original idea and coding.
- [AntonEvmenenko](https://github.com/AntonEvmenenko) — coding.
- [Max Logaev](https://github.com/mxlgv) — coding.

### PlayStation Vita adaptation
- [Loki D.S.](https://github.com/LokiDSx) — Vita port.

### Original Gravity Defied
The original game was developed by Codebrew Software. The original game credits include Tors Björn Henrik Johansson, Set Elis Norman and Per David Jacobsson.

See [UPSTREAM.md](UPSTREAM.md) for source attribution and [LICENSE.md](LICENSE.md) for the license applying to the GPL-licensed code.

