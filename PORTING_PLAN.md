# Porting plan

## Baseline

The project pins the PlayStation Vita adaptation as a Git submodule at `upstream/`, rather than copying its repository history into this repository. The pinned revision is recorded in the gitlink. Initialize it with:

```sh
git clone --recurse-submodules https://github.com/The1Day/gravity-defied-nx.git
```

If the repository was cloned without submodules:

```sh
git submodule update --init --recursive
```

## Milestone 1 — Switch build

- [ ] Add a Switch-specific build configuration using devkitPro/devkitA64 and libnx.
- [ ] Link the Switch SDL2, SDL2_image and SDL2_ttf portlibs.
- [ ] Generate an `.nro` with the Switch homebrew toolchain.
- [ ] Keep Vita-specific build logic isolated in the upstream submodule.

## Milestone 2 — Platform adaptation

- [ ] Replace Vita joystick button IDs with SDL GameController mappings for Joy-Con and Pro Controller.
- [ ] Handle controller connection/disconnection and analog stick deadzones.
- [ ] Map + to pause/back and define gameplay/menu-specific button behavior.
- [ ] Replace Vita `ux0:data` paths with a writable Switch save/data directory.
- [ ] Verify directory creation and persistence on SD/save data.

## Milestone 3 — Runtime resources

- [ ] Audit the provenance and licenses of every image, font, and track data file.
- [ ] Choose a resource layout suitable for Switch (ROMFS for read-only data; writable storage for mods/saves).
- [ ] Do not commit proprietary original game data or assets without permission.

## Milestone 4 — CI and release

- [ ] Add reproducible GitHub Actions build using a devkitPro Switch build environment.
- [ ] Upload the generated NRO as a workflow artifact.
- [ ] Test on emulator and real hardware before creating a release.

## Current limitations

The repository is not yet buildable for Switch. The submodule is the source baseline, not a completed port. No NRO or game data is included.
