#!/usr/bin/env bash
# Read-only checks. A missing plugin and an unsupported plugin need different fixes.
set -u
echo "Session ${XDG_SESSION_TYPE:-unknown}"
pacman -Q | grep -Ei 'darkly|^kwin |^kdecoration |^plasma-workspace |kwin.*corner' || true
shopt -s nullglob
count=0
for base in /usr/lib/qt6/plugins /usr/local/lib/qt6/plugins "$HOME/.local/lib/qt6/plugins"; do
    for file in "$base"/kwin/effects/plugins/{*loating*itle*,*shapecorners*}.so; do
        pacman -Qo "$file" || true
        if [[ "$file" == *shapecorners* ]]; then ((count+=1)); fi
    done
done
if (( count == 0 )); then echo "No ShapeCorners plugin found in standard paths. Check the build log and package installation."; fi
if (( count > 1 )); then echo "Multiple ShapeCorners plugins found. Check package ownership before removing any."; fi
for name in floatingTitlebar kwin4_effect_shapecorners blur; do
    for action in isEffectSupported isEffectLoaded; do
        printf '%-27s %-20s ' "$name" "$action"
        busctl --user call org.kde.KWin /Effects org.kde.kwin.Effects "$action" s "$name" || true
    done
done
if (( count )); then
    echo "If unsupported after a fresh login, check journalctl --user -b | grep -iE 'shapecorners|undefined symbol|incompatible plugin'"
fi
