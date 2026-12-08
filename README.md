# Gravity Defied NX

Nintendo Switch homebrew port of Gravity Defied, based on the C++/SDL2 implementation and its PlayStation Vita adaptation.

> **Status: early porting setup.** The upstream Vita project is pinned as a Git submodule. The Switch build configuration and platform adaptations are not implemented yet.

## Upstream projects

- [Gravity Defied C++](https://github.com/rgimad/gravity_defied_cpp) — original C++/SDL2 reconstruction.
- [Gravity Defied Vita](https://github.com/LokiDSx/Gravity-Defied-Vita) — initial source baseline, pinned under `upstream/`.

Clone this repository with its submodule:

```sh
git clone --recurse-submodules https://github.com/The1Day/gravity-defied-nx.git
```

If already cloned:

```sh
git submodule update --init --recursive
```

The imported code retains its upstream notices and GPL-2.0 license. See [UPSTREAM.md](UPSTREAM.md) and [PORTING_PLAN.md](PORTING_PLAN.md).

This project is not affiliated with Codebrew Software. Gravity Defied, its name, logo, brand, and original game materials remain the property of their respective rights holders.

## Build status

A Nintendo Switch build is not available yet. The Vita-specific controller and filesystem code must be adapted for Switch, and the project must be configured against devkitPro/libnx and the Switch SDL2 portlibs.

The upstream submodule contains the Vita project's resources. This repository does not separately redistribute or repackage them. Their provenance and redistribution permissions must be reviewed before including any original game data or assets in a Switch release.

## License

The imported C++ code is distributed under GNU GPL v2. See [LICENSE.md](LICENSE.md) in the upstream source and retain upstream copyright notices in modified files. Any additional third-party resources may have separate licenses.
