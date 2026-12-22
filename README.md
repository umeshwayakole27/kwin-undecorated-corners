<div align="center">

# KWin Undecorated Corners

Round windows that draw their own frames while leaving KWin decorations alone.

[![Arch package](https://github.com/umeshwayakole27/kwin-undecorated-corners/actions/workflows/arch.yml/badge.svg?branch=main)](https://github.com/umeshwayakole27/kwin-undecorated-corners/actions/workflows/arch.yml)
![Platform](https://img.shields.io/badge/KWin-6.8%2B%20Wayland-1D99F3?logo=kde&logoColor=white)
[![License](https://img.shields.io/badge/license-GPL--3.0-64748B)](LICENSE)

[Compatibility](#compatibility) · [Install](#install) · [Verify](#verify) · [Maintenance](docs/maintenance.md) · [Report an issue](https://github.com/umeshwayakole27/kwin-undecorated-corners/issues/new)

</div>

## Compatibility

Use this effect when an app such as Brave has square bottom corners while your other windows are already rounded. It checks whether KWin supplies the window decoration, so one global setting covers eligible apps without per-window rules.

| What you want to round | What controls it |
| --- | --- |
| An ordinary window or dialog with no KWin decoration | **This effect**, including eligible browser windows |
| The two corners directly below a detached Darkly titlebar | [Darkly](https://github.com/Bali10050/Darkly) and its `floatingTitlebar` effect |
| A window with a Breeze, Darkly or other KWin decoration | The selected window decoration |
| A panel, launcher or tooltip | Your Plasma Style, such as [Darkly Frost](https://github.com/umeshwayakole27/darkly-frost) |

> [!IMPORTANT]
> The effect clips pixels from the outside of a window. If Firefox already draws a larger transparent corner, a smaller radius cannot fill it back in. Internal browser toolbars and tabs keep their own shape.

## Install

Arch Linux x86_64 · Plasma Wayland · KWin 6.8 or newer

This package shares the plugin ID, shaders and settings of [KDE-Rounded-Corners](https://github.com/matinlotfali/KDE-Rounded-Corners). Install only one version. If pacman reports a file conflict, check which package owns the file before proceeding. Avoid forced overwrites.

### Build against your installed KWin

On an updated system with Git and `base-devel`, review the [PKGBUILD](PKGBUILD) and [patch](undecorated.patch). Run as your regular user.

```sh
git clone --depth 1 https://github.com/umeshwayakole27/kwin-undecorated-corners.git
cd kwin-undecorated-corners
bash tools/build.sh
```

The script downloads the pinned upstream source, builds the plugin and prompts for installation. It saves a timestamped `build-*.log` in the repository. Keep edits outside `src/` and save any previous package archive you want to keep before rebuilding.

<details>
<summary><strong>Low-memory builds, build-only mode and prebuilt packages</strong></summary>

- Limit compilation to one job with `env BUILD_JOBS=1 bash tools/build.sh`.
- Build without installing the resulting package with `makepkg -Cs`.
- Successful [main branch builds](https://github.com/umeshwayakole27/kwin-undecorated-corners/actions/workflows/arch.yml?query=branch%3Amain) retain the unsigned **kwin-undecorated-corners-arch** artifact for 30 days. Check the KWin version in the build log. A local build is preferable if your distribution ships a different KWin build.

</details>

### Enable the effect

1. Log out of Plasma and sign back in.
2. Open **System Settings → Desktop Effects** and search for **Rounded Corners**.
3. Enable **Rounded Corners (undecorated windows)** and click **Apply**.
4. Open its settings to adjust the active and inactive radii together.

| Setting | Default on a fresh configuration |
| --- | --- |
| Active and inactive radius | 12 logical pixels each |
| Shape | Circular |
| Primary and secondary outlines | Off |
| Tiled, maximized and fullscreen rounding | Off |

Existing ShapeCorners preferences take precedence. Darkly scales its own radius by the decoration spacing. The two settings are independent, so copying the same number may produce different curves.

## Verify

From the repository directory, run the read-only checker.

```sh
bash tools/check.sh
```

Look for these two results. The separate `floatingTitlebar` and `blur` checks are informational.

```text
kwin4_effect_shapecorners   isEffectSupported    b true
kwin4_effect_shapecorners   isEffectLoaded       b true
```

**Check the result on screen**

Restore a browser window and move it away from the screen edges. Toggle the effect and inspect the bottom corners. A Dolphin window with a Darkly decoration should keep its existing shape throughout.

| Result | Next step |
| --- | --- |
| No ShapeCorners plugin found | Check the first compiler or packaging error in the latest build log. |
| Supported, but unloaded | Enable the effect and apply the change. |
| Unsupported after a fresh login | Check the journal for incompatible plugins and rebuild against the installed KWin. |
| Loaded, but still square | Check the window state, existing exclusion rules and whether KWin already decorates it. |

See [diagnostics and maintenance](docs/maintenance.md) for the journal commands and patch update procedure.

## Update or remove

After a KWin upgrade, rebuild if the plugin no longer loads. From the existing clone, run the command below and log out and back in.

```sh
git pull --ff-only && bash tools/build.sh
```

To uninstall, disable the effect, log out and back in, then run `sudo pacman -R kwin-undecorated-corners`. Your window decoration and saved preferences remain in place.

## About the patch

This package adapts [KDE-Rounded-Corners v0.7.2](https://github.com/matinlotfali/KDE-Rounded-Corners) by Matin Lotfaliei, Rob and contributors. The [patch](undecorated.patch) filters windows when they open and during painting, leaves Breeze preferences alone and makes the effect opt-in. [verify.py](verify.py) tests the filter against 256 simulated cases. Live rendering still depends on KWin and the application.

Distributed under [GPL-3.0](LICENSE).
