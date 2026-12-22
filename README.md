# KWin Undecorated Corners

A separate Arch package for KWin Wayland, based on [KDE-Rounded-Corners](https://github.com/matinlotfali/KDE-Rounded-Corners) v0.7.2 by Matin Lotfaliei, Rob and contributors. It filters normal windows and dialogs by whether KWin supplies their decoration. No application names or per-window rules are required.

| Window | Owner of the shape |
| --- | --- |
| Darkly floating titlebar and the two client corners directly below it | Darkly decoration and floatingTitlebar effect |
| Window with any other KWin decoration | Existing decoration |
| Undecorated normal window or dialog, including eligible browser windows | This optional effect |
| Panel, menu, tooltip or desktop | Excluded by the normal-window and dialog filter |

Clipping can remove square pixels. It cannot restore missing pixels where a browser already drew a larger transparent radius, reshape the browser's internal toolbar, or reconstruct a client shadow. The default is 12 logical pixels for active and inactive windows. Darkly scales its own setting by spacing, so these values are independent. Adjust both once in the effect's global settings. Tiled, maximized and fullscreen rounding are off by default.

## Install and verify

Successful main branch [Arch builds](../../actions/workflows/arch.yml) retain the package for 30 days. These are unsigned CI builds for the KWin available in Arch at build time. Prefer a local build against your installed KWin, especially on other Arch-based distributions.

On updated x86_64 Arch with base-devel and Git, review PKGBUILD and undecorated.patch. Use a regular account. The build script uses makepkg's clean build and force options. Keep local changes outside src and save any previous build archive before rebuilding.

```sh
git clone https://github.com/umeshwayakole27/kwin-undecorated-corners.git
cd kwin-undecorated-corners
bash tools/build.sh
```

With a ZIP, run the last command inside the extracted kwin-undecorated-corners directory. The script writes a timestamped build log and propagates the makepkg exit status. Use `env BUILD_JOBS=1 bash tools/build.sh` for a low-memory build. To build without installing use `makepkg -Cs`.

1. This package shares the ShapeCorners plugin ID, shaders and configuration with upstream and the older local package. Use only one. Check file ownership if pacman reports a conflict. Do not force an overwrite.
2. Log out completely and back in. Enable **Rounded Corners (undecorated windows)** under **Desktop Effects**. A prior ShapeCorners configuration can override the defaults. Leave normal windows and dialogs enabled and clear any old filters you no longer want.
3. Run `bash tools/check.sh`. Look for supported and loaded results of `b true` for kwin4_effect_shapecorners. Compare a restored Brave or Firefox window with an untiled Dolphin window. Check all four corners and the gap below Dolphin's titlebar.
4. For rollback, disable the effect, log out and back in, then run `sudo pacman -R kwin-undecorated-corners`. This preserves Darkly and the user's settings.

See [diagnostics and updates](docs/maintenance.md). The effect uses the upstream GPL code and retains its copyright notices. This independent package does not replace KWin or install a decoration.
