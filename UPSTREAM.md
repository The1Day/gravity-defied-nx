# Upstream attribution and third-party materials

## Source code

The source baseline is [LokiDSx/Gravity-Defied-Vita](https://github.com/LokiDSx/Gravity-Defied-Vita), included as the `upstream/` Git submodule at revision:

```
6634a15026dd17af7152fb1111cfdad9bd36cb84
```

The Vita project is based on [rgimad/gravity_defied_cpp](https://github.com/rgimad/gravity_defied_cpp).

The upstream README credits the C++ / SDL2 implementation to [rgimad](https://github.com/rgimad), [AntonEvmenenko](https://github.com/AntonEvmenenko) and [Max Logaev](https://github.com/mxlgv), and the Vita adaptation to [Loki D.S.](https://github.com/LokiDSx). The original game credits list Tors Björn Henrik Johansson, Set Elis Norman and Per David Jacobsson.

The upstream source code is licensed under **GNU General Public License, version 2 (GPL-2.0)**. A copy is provided in [LICENSE.md](LICENSE.md). Preserve upstream copyright and license notices. Modified upstream files must carry prominent notices describing the changes and their dates, as required by GPL-2.0 section 2(a).

This Nintendo Switch port is an independent adaptation. It is not the original Vita project and is not affiliated with Codebrew Software.

## Original game materials

The upstream repository includes game-specific resources, including graphics, fonts, level data and other materials associated with Gravity Defied. These materials are not automatically covered by the GPL license for the source code.

The GPL license of the source code does not grant permission to redistribute third-party game assets, trademarks, logos or other proprietary materials. Their rights remain with their respective owners. The presence of such files in a public upstream repository or in a prior Vita release must not be treated as proof of a separate redistribution license or authorization.

The current Switch build embeds selected files from the upstream `assets/` directory into the NRO. Before publicly distributing a binary containing those resources, obtain the necessary permission or change the build/distribution model so users provide their own legally obtained game data.

## Project-specific files

Switch-specific changes to upstream source files are applied by `tools/apply_switch_patch.py`, the canonical and only platform-patching mechanism. The script adds a dated, prominent change notice to each modified upstream file, while preserving its original copyright and license notices. Do not maintain a parallel partial patch file. Switch-specific build scripts and documentation are maintained in this repository. Their licensing follows the GPL-2.0 terms for the derivative program, except for separately identified materials with their own license or rights notice.

The repository icon at `patches/icon.jpg` is a project-provided asset; it does not grant rights to any original Gravity Defied artwork used elsewhere.
