# Scope

Maintain a thin downstream patch to KDE-Rounded-Corners and an Arch recipe.
Do not fork Darkly, install KWin, write Breeze preferences or add application
rules. Keep the plugin ID stable and guard against duplicate package ownership.

## Change review

- Review eligibility at initial redirection and each paint. Preserve dynamic
  decoration changes, inactive windows and exclusion handling.
- Never edit makepkg's generated src tree as the durable fix. Refresh
  undecorated.patch from a clean tree at the exact pin.
- Keep defaults opt-in. Match both radii and preserve fullscreen, tiling and
  maximization exclusions. Check documentation before changing policy.
- Run bash tests/run.sh against unpatched source, refresh local checksums, bump
  pkgrel and run a clean Arch build. Report any missing real KWin testing.
