pkgname=kwin-undecorated-corners
pkgver=0.7.2
pkgrel=2
pkgdesc='Round undecorated normal windows and dialogs on KWin Wayland'
url='https://github.com/umeshwayakole27/kwin-undecorated-corners'
arch=(x86_64)
license=('GPL-3.0-only')
depends=('kwin>=6.8' qt6-base kcmutils kconfigwidgets ki18n libepoxy libxcb)
makedepends=(cmake git extra-cmake-modules vulkan-headers qt6-tools python)
conflicts=(kwin-rounded-undecorated-local kwin-effect-rounded-corners kwin-effect-rounded-corners-git
           kwin-rounded-corners kwin-rounded-corners-git)
options=(!debug !emptydirs)
_commit=02985352491c5d2a87d0ea6925d335e4be953e69
source=("corners-upstream::git+https://github.com/matinlotfali/KDE-Rounded-Corners.git#commit=$_commit"
        'undecorated.patch' 'verify.py')
sha256sums=('SKIP' 'fc9d34fb4f4f4725db8089d90f763560b2e7ec7e78e3584f054cb8ed9d2df16e' '7dd68c70adf02679881b6e71dbf18b58a89e01fc92e824d9d4d4db6eb58215d0')

prepare() {
    cd "$srcdir/corners-upstream"
    [[ "$(git rev-parse HEAD)" == "$_commit" ]] || return 1
    git apply --check "$srcdir/undecorated.patch" || return 1
    git apply "$srcdir/undecorated.patch"
}

build() {
    cmake -S "$srcdir/corners-upstream" -B "$srcdir/build" \
        -DCMAKE_INSTALL_PREFIX=/usr -DKDE_INSTALL_PLUGINDIR=lib/qt6/plugins \
        -DKDE_INSTALL_DATADIR=share -DCMAKE_BUILD_TYPE=Release -DKWIN_X11=OFF
    cmake --build "$srcdir/build" --parallel "${BUILD_JOBS:-2}"
}

check() {
    python "$srcdir/verify.py" "$srcdir/corners-upstream"
}

package() {
    DESTDIR="$pkgdir" cmake --install "$srcdir/build"
    local base="$pkgdir/usr/lib/qt6/plugins/kwin/effects" file
    for file in "$base/plugins/kwin4_effect_shapecorners.so" \
                "$base/configs/kwin_shapecorners_config.so" \
                "$pkgdir/usr/share/kwin/shaders/"shapecorners{,_core}.frag; do
        [[ -s "$file" ]] || { printf 'Missing installed file %s\n' "$file" >&2; return 1; }
    done
    [[ ! -e "$pkgdir/usr/lib/qt6/plugins/org.kde.kdecoration3" ]] || return 1
}
