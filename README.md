# Gravity Defied NX

Unofficial Nintendo Switch homebrew port of **Gravity Defied**, based on the C++/SDL2 implementation and the PlayStation Vita adaptation.

> **Status:** the Switch NRO build is working in GitHub Actions. The generated NRO has been confirmed to launch through Sphaira Forwarder. Controller behavior and broader hardware compatibility should be tested on the target console before describing them as fully supported.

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

The platform patch is applied to the checked-out `upstream/` submodule. If you need to re-run the patch script, reset the submodule first:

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
- [x] Launch confirmed through Sphaira Forwarder.
- [ ] Complete Joy-Con / Pro Controller validation on hardware.
- [ ] Verify save persistence and all runtime features across supported consoles/firmware.

## Game data and redistribution

The upstream repository contains game-specific graphics, fonts, level data and other resources. The current build embeds resources from that upstream source tree into the NRO. The GPL license for the source code does **not** grant rights to third-party game assets, trademarks or artwork.

Do not assume that the source-code license authorizes redistribution of those materials. Public binary distribution must be limited to content that the project has permission to redistribute, or be changed to require users to provide their own legally obtained game data.

## Attribution and disclaimer

This is an independent, unofficial homebrew project. It is not affiliated with, endorsed by, or sponsored by Codebrew Software. **Gravity Defied**, its name, logo, trademarks and original game materials remain the property of their respective rights holders.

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

