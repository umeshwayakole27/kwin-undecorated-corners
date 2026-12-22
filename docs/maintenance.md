# Diagnostics and updates

## Diagnose installation separately from runtime

Run `bash tools/check.sh` in the current Wayland session.

- Missing file or package — inspect the final build log. Find the first compiler or CMake error above the makepkg failure summary. A false D-Bus support result alone does not identify the reason.
- Installed but unsupported after login — inspect the journal command printed by the checker. Check mismatched KWin libraries, plugin directories, duplicate effects and OpenGL support. Rebuild against the installed KWin after a full system upgrade and log back in.
- Supported but unloaded — enable the effect under Desktop Effects. If it still fails, inspect shader errors and the packaged files with `pacman -Ql kwin-undecorated-corners`.
- Loaded but square — test a normal restored window away from the screen edges. Check global radius and exclusion settings. A KWin-decorated window is deliberately skipped. The corners under a floating bar require Darkly's own floating titlebar, rounded corners and a positive radius. Check that floatingTitlebar is loaded.

Only share relevant, redacted log lines. Keep machine paths and user data out of Git.

## Maintain the smallest possible patch

Use `bash tools/upstream.sh` to compare the pin and newest stable tag. The scheduled Arch build checks the pin weekly. A tag mismatch flags the job for review. There is no automatic rebase or installation. KWin ABI changes can require a rebuild even if the pin is current.

Check the upstream metadata, Window::hasEffect, Effect::windowAdded, drawing paths,
Breeze configuration writes, shader installation and API guards. Test a clean checkout using `bash tests/run.sh /path/to/KDE-Rounded-Corners`. When updating, amend the patch against that checkout and run the test again. Change _commit, pkgver and pkgrel. Regenerate local hashes with `updpkgsums` from pacman-contrib. Run `makepkg -Cfs`, inspect the archive and test a fresh login. To prepare for a separate AUR submission use `makepkg --printsrcinfo > .SRCINFO`.

To rebuild the current version after a KWin change, run `git pull --ff-only` and `bash tools/build.sh`. Save the prior working package separately. If the build fails, keep the effect disabled until the compatibility issue is resolved.

If upstream adds an undecorated-only mode, verify decorated windows remain unchanged, no Breeze preference is rewritten and both focus states match. If Plasma or Darkly starts handling client-side windows itself, disable this effect first and repeat the same checks. Remove the extra package if it is redundant. Never stack two clippers on the same window.
