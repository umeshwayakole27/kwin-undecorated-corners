"""Compile the patched eligibility function with a mock window, independently of KWin."""
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import xml.etree.ElementTree as ET

if not __debug__:
    raise RuntimeError("Run without Python optimization")
src = Path(sys.argv[1]) / "src"
assert not json.loads((src / "metadata.json").read_text())["KPlugin"]["EnabledByDefault"]
options = ET.parse(src / "kcm/options.kcfg")
for field, value in {
    "Size": "12", "InactiveCornerRadius": "12", "UseSquircleShape": "false",
    "OutlineThickness": "0", "InactiveOutlineThickness": "0",
    "SecondOutlineThickness": "0", "InactiveSecondOutlineThickness": "0",
    "DisableRoundTile": "true", "DisableRoundMaximize": "true", "DisableRoundFullScreen": "true",
}.items():
    assert options.find(f".//*[@name='{field}']")[0].text == value, field
effect = (src / "Effect.cpp").read_text()
assert effect.count("WriteBreezeConfig(") == 1 and "void ShapeCorners::Effect::WriteBreezeConfig(" in effect
assert "!kwindow->hasDecoration()" in effect
window = (src / "Window.cpp").read_text()
start = window.index("bool ShapeCorners::Window::hasEffect")
stop = window.index("bool ShapeCorners::Window::hasRoundCorners")
method = window[start:stop].replace("ShapeCorners::", "")
fixture = """
#include <cassert>
struct Config {
    static bool includeNormalWindows() { return true; }
    static bool includeDialogs() { return true; }
};
struct Mock {
    bool decorated, normal, dialog, visible, hidden;
    bool hasDecoration() const { return decorated; }
    bool isNormalWindow() const { return normal; }
    bool isDialog() const { return dialog; }
    Mock expandedGeometry() const { return *this; }
    bool isValid() const { return true; }
    bool isVisible() const { return visible; }
    bool isHiddenByShowDesktop() const { return hidden; }
};
struct Window {
    Mock *w;
    bool isExcluded, isIncluded;
    bool hasEffect(bool) const;
    bool hasRoundCorners() const { return true; }
    bool hasOutline() const { return false; }
};
""" + method + """
int main() {
    for (int bits = 0; bits < 256; ++bits) {
        Mock m{bool(bits&1), bool(bits&2), bool(bits&4), bool(bits&8), bool(bits&16)};
        Window v{&m, bool(bits&32), bool(bits&64)};
        const bool painting = bits&128;
        const bool eligible = !m.decorated && (m.normal || m.dialog) && !v.isExcluded;
        assert(v.hasEffect(painting) == (eligible && (painting || (m.visible && !m.hidden))));
    }
}
"""
with tempfile.TemporaryDirectory() as tmp:
    executable = Path(tmp) / "check"
    subprocess.run(["c++", "-std=c++20", "-x", "c++", "-", "-o", executable],
                   input=fixture, text=True, check=True)
    subprocess.run([executable], check=True)
print("256 eligibility cases, default settings and Breeze call checks passed.")
