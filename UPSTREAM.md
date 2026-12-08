# Upstream attribution and third-party materials

## Source code

The source baseline is [LokiDSx/Gravity-Defied-Vita](https://github.com/LokiDSx/Gravity-Defied-Vita), included as the `upstream/` Git submodule at revision:

```
6634a15026dd17af7152fb1111cfdad9bd36cb84
```

The Vita project is based on [rgimad/gravity_defied_cpp](https://github.com/rgimad/gravity_defied_cpp).

The upstream README credits the C++ / SDL2 implementation to [rgimad](https://github.com/rgimad), [AntonEvmenenko](https://github.com/AntonEvmenenko) and [Max Logaev](https://github.com/mxlgv), and the Vita adaptation to [Loki D.S.](https://github.com/LokiDSx). The original game credits list Tors Björn Henrik Johansson, Set Elis Norman and Per David Jacobsson.

The upstream program code is licensed under the **GNU General Public License, version 2 (GPL-2.0)**. This Switch project follows that licensing model for the program code and its platform-specific modifications. A copy of the license is provided in [LICENSE.md](LICENSE.md).

Preserve all upstream copyright and license notices. Modified upstream files must carry prominent notices describing the changes and their dates, as required by GPL-2.0 section 2(a). The canonical Switch modification script, `tools/apply_switch_patch.py`, adds these notices.

This Nintendo Switch port is an independent adaptation. It is not the original Vita project and is not affiliated with Codebrew Software.

## Original game materials and asset rights

The upstream repository contains game-specific resources associated with Gravity Defied, including graphics, fonts, level data and other materials. The current Switch build embeds all 12 files from the upstream `assets/` directory into the NRO. The inventory, file sizes, visual classifications and embedded font-license metadata are recorded in [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md).

The GPL-2.0 licensing of the program code does **not** relicense these original game materials or grant a separate right to redistribute them. Their copyright and other applicable rights remain with their respective rights holders. This repository's attribution and disclaimer identify their origin; they do not claim ownership or grant additional permissions.

The fact that assets are present in an upstream repository, or were included in a previous Vita project or release, must not by itself be treated as proof that they are available for unrestricted redistribution. The code license and the rights status of bundled game data are separate matters.

Accordingly, this repository documents the code under GPL-2.0 while identifying original game assets as third-party materials. A binary distribution that includes those assets may require a separate rights basis; otherwise, the build/distribution model should be changed so users supply their own game data.

## Project-specific files

Switch-specific changes to upstream source files are applied by `tools/apply_switch_patch.py`, the canonical and only platform-patching mechanism. The script adds a dated, prominent change notice to each modified upstream file, while preserving its original copyright and license notices. Do not maintain a parallel partial patch file. Switch-specific build scripts and documentation are maintained in this repository. Their licensing follows the GPL-2.0 terms for the derivative program, except for separately identified materials with their own license or rights notice.

The repository icon at `patches/icon.jpg` is a project-provided asset; it does not grant rights to any original Gravity Defied artwork used elsewhere.
