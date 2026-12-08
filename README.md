# Gravity Defied NX

Nintendo Switch homebrew port of Gravity Defied, based on the C++/SDL2 implementation and its PlayStation Vita adaptation.

> **Status: source import / Switch port not yet buildable.** This repository currently contains the upstream game code. The Switch platform layer, build configuration, and legally distributable game resources are being prepared.

## Upstream projects

- [Gravity Defied C++](https://github.com/rgimad/gravity_defied_cpp) — original C++/SDL2 reconstruction.
- [Gravity Defied Vita](https://github.com/LokiDSx/Gravity-Defied-Vita) — platform adaptation used as the initial code base.

The imported source retains its upstream notices. This project is not affiliated with Codebrew Software. Gravity Defied, its name, logo, brand, and original game materials remain the property of their respective rights holders.

## Build status

A Nintendo Switch build is not available yet. The Vita-specific SDL input and filesystem code must be adapted for Switch, and the project must be configured against devkitPro/libnx and the Switch SDL2 portlibs.

Original game resources are intentionally not included in this initial source import. Their provenance and redistribution permissions must be reviewed before adding them. Do not place proprietary game data in this repository.

## License

The imported C++ code is distributed under GNU GPL v2. See [LICENSE.md](LICENSE.md) and retain upstream copyright notices in modified files. Any additional third-party resources may have separate licenses.
