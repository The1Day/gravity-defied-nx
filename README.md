# Gravity Defied NX

Unofficial Nintendo Switch homebrew port of Gravity Defied, based on the C++/SDL2 implementation and its PlayStation Vita adaptation.

> **Status: early porting.** An initial Switch CMake/NRO pipeline is in place. The first successful cross-build and runtime testing are still pending; controller adaptation is not complete.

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

## Build for Nintendo Switch

Install devkitPro with the Switch development tools and SDL2 portlibs:

```sh
dkp-pacman -Syu
dkp-pacman -S --needed switch-dev switch-sdl2 switch-sdl2_image switch-sdl2_ttf
```

From the repository root, apply the platform patch and configure/build:

```sh
git -C upstream apply ../patches/0001-switch-save-path.patch
aarch64-none-elf-cmake -S . -B build -G Ninja -DCMAKE_BUILD_TYPE=Release
cmake --build build --parallel
```

The NRO is generated at `build/gravity-defied-nx.nro`. The same steps are used by GitHub Actions. If the patch has already been applied, do not apply it a second time; reset the submodule first with `git -C upstream reset --hard`.

## Current limitations

- The Switch CMake configuration and CI pipeline are initial scaffolding and have not yet been verified by a successful build.
- Switch controller input still needs a dedicated implementation and hardware testing.
- The Switch save path is `sdmc:/switch/gravity-defied-nx`.
- The upstream submodule includes original game resources. Their provenance and redistribution permissions must be reviewed before publishing an NRO or redistributing those resources.

See [UPSTREAM.md](UPSTREAM.md) and [PORTING_PLAN.md](PORTING_PLAN.md).

This project is not affiliated with Codebrew Software. Gravity Defied, its name, logo, brand, and original game materials remain the property of their respective rights holders.

## License

The imported C++ code is distributed under GNU GPL v2. See `upstream/LICENSE.md` after initializing the submodule. Preserve upstream copyright and license notices in modified files.
