# Porting and release plan

## Baseline

- [x] Pin the PlayStation Vita adaptation as a Git submodule at `upstream/`.
- [x] Preserve upstream attribution and GPL-2.0 notices.
- [x] Centralize Switch source modifications in one script and add dated change notices to modified upstream files.
- [x] Add a Nintendo Switch CMake target and NRO packaging target.
- [x] Add a GitHub Actions workflow for a Switch build.
- [x] Redirect save/mod data to `sdmc:/switch/gravity-defied-nx`.

## Milestone 1 — Switch build

- [x] Add a Switch-specific build configuration using devkitPro/devkitA64 and libnx.
- [x] Link SDL2, SDL2_image and SDL2_ttf through devkitPro pkg-config metadata.
- [x] Package NRO with `elf2nro`, NACP metadata and `patches/icon.jpg`.
- [x] Verify a successful GitHub Actions build and artifact upload (Run #27).
- [x] Confirm that the generated NRO launches through Sphaira Forwarder.

## Milestone 2 — Platform adaptation and runtime

- [x] Add Switch-specific controller event handling through the canonical `tools/apply_switch_patch.py` script.
- [x] Add GPL-2.0 §2(a) dated change notices to modified upstream files.
- [x] Remove the obsolete partial patch file to avoid conflicting sources of truth.
- [x] Verify controller input on Nintendo Switch hardware.
- [ ] Test additional Joy-Con / Pro Controller combinations, connection/disconnection and analog stick edge cases.
- [x] Replace Vita save paths with a Switch SD-card data directory.
- [ ] Verify directory creation and save persistence on console.

## Milestone 3 — Licensing and resources

- [x] Add GPL-2.0 license text and upstream attribution.
- [x] Document that original game resources are not covered by the source-code GPL license.
- [x] Inventory all 12 upstream assets embedded by the Switch build.
- [x] Inventory additional Vita-only screenshots, icons and media present in the upstream submodule but not embedded in the NRO.
- [x] Identify the bundled Open Sans font metadata as Apache-2.0 and add its license text and third-party notice.
- [x] Document the project decision to include original game data from the pinned upstream project with provenance and third-party notices.
- [x] Keep original game assets explicitly separate from the GPL-2.0 program-code license.
- [ ] Obtain or independently verify a separate redistribution authorization for original game assets; attribution alone does not establish it.

## Milestone 4 — Public release

- [x] Verify the CI NRO artifact.
- [ ] Update repository visibility after the source tree and licensing notices are ready.
- [ ] Verify that the public source checkout builds from a clean clone.
- [ ] Prepare release notes and installation instructions.
- [ ] Publish a binary only after the resource-distribution issue is resolved.
