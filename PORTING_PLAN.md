# Porting plan

## Baseline

- [x] Pin the PlayStation Vita adaptation as a Git submodule at `upstream/`.
- [x] Preserve upstream attribution and GPL-2.0 notices.
- [x] Add an initial Switch CMake target and NRO packaging target.
- [x] Add a GitHub Actions workflow for a Switch build.
- [x] Add a patch that redirects save/mod data to `sdmc:/switch/gravity-defied-nx`.

## Milestone 1 — Switch build

- [x] Add a Switch-specific build configuration using devkitPro/devkitA64 and libnx.
- [x] Link SDL2, SDL2_image and SDL2_ttf through devkitPro pkg-config metadata (static portlibs).
- [x] Add NRO packaging with `elf2nro`.
- [ ] Confirm a successful clean CI build and resolve compiler/linker errors.
- [ ] Test the NRO on emulator and real hardware.

## Milestone 2 — Platform adaptation

- [ ] Replace Vita joystick button IDs with SDL joystick mappings for Joy-Con and Pro Controller.
- [ ] Handle controller connection/disconnection and analog stick deadzones.
- [ ] Map + to pause/back and define gameplay/menu-specific button behavior.
- [x] Replace Vita save paths with a Switch SD-card data directory (patch applied in CI).
- [ ] Verify directory creation and persistence on Switch.

## Milestone 3 — Runtime resources

- [ ] Audit provenance and licenses of every image, font, and track data file.
- [ ] Decide how read-only resources are packaged (ROMFS or embedded resources).
- [ ] Do not publish an NRO containing proprietary original game data without permission.

## Milestone 4 — CI and release

- [x] Add a GitHub Actions workflow that configures and builds the NRO.
- [ ] Verify artifact upload after a successful build.
- [ ] Test on console before creating a release.

## Current limitations

The CMake and workflow setup is an initial implementation and has not yet been confirmed by a successful CI build. Controller input still requires Switch-specific implementation. The Vita submodule contains bundled game resources; the current build embeds them, so do not redistribute resulting binaries until the resource provenance and permissions have been reviewed.
