# Rögzített Python 3.10 + Qt 5.15 csomagolás. Csak Windows x64-en futtatandó.
import sys
import os
from pathlib import Path
import PySide2
from PyInstaller.utils.hooks import collect_all, collect_data_files

if sys.platform != 'win32' or sys.version_info[:2] != (3, 10):
    raise RuntimeError('A kiadáshoz Windows x64 és Python 3.10 szükséges.')

variant = os.environ.get('EDPD_BUILD_VARIANT', 'manager')
if variant not in ('manager', 'viewer'):
    raise RuntimeError('Unknown application variant')
from PyInstaller.utils.win32.versioninfo import (FixedFileInfo, StringFileInfo, StringStruct, StringTable,
                                                VarFileInfo, VarStruct, VSVersionInfo)
from edpd import DISPLAY_NAME, VIEWER_DISPLAY_NAME, __version__

app_name = 'EPDB-Betekinto' if variant == 'viewer' else 'EPDB-Manager'
display_name = VIEWER_DISPLAY_NAME if variant == 'viewer' else DISPLAY_NAME
version = (*map(int, __version__.split('.')), 0)
version_info = VSVersionInfo(
    ffi=FixedFileInfo(filevers=version, prodvers=version, mask=0x3F, flags=0,
                      OS=0x40004, fileType=1, subtype=0, date=(0, 0)),
    kids=[
        StringFileInfo([StringTable('040E04B0', [
            StringStruct('ProductName', display_name),
            StringStruct('FileDescription', display_name),
            StringStruct('FileVersion', __version__),
            StringStruct('ProductVersion', __version__),
            StringStruct('OriginalFilename', app_name + '.exe'),
        ])]),
        VarFileInfo([VarStruct('Translation', [0x040E, 1200])]),
    ],
)
entry = 'run_betekinto.py' if variant == 'viewer' else 'run_edpd.py'

fitz_data, fitz_binaries, fitz_imports = collect_all('fitz')
a = Analysis([entry], pathex=['src'], binaries=fitz_binaries,
             datas=fitz_data + collect_data_files('edpd') + [('licenses', 'licenses')], hiddenimports=fitz_imports,
             excludes=['PySide6', 'PyQt6', 'PyQt5', 'tkinter', 'numpy'],
             noarchive=False)

# Ne szivárogjon be a modern runner System32/VS telepítésének új VC-runtime-ja.
# A PySide2 wheel saját, korabeli alkalmazáslokális DLL-jeit csomagoljuk.
qt_root = Path(PySide2.__file__).parent
vc = {p.name.lower(): str(p) for p in qt_root.glob('*.dll')
      if p.name.lower().startswith(('msvcp140', 'vcruntime140', 'concrt140', 'vcomp140', 'vcamp140', 'vccorlib140'))}
# A Python saját C-runtime-ját a vele kiadott 3.10.11 DLL-ekből tartjuk meg.
# Ezek szintén a régi Windows alapot célozzák, nem a runner System32 DLL-jei.
for name in ('vcruntime140.dll', 'vcruntime140_1.dll'):
    candidates = [Path(sys.base_prefix) / name, Path(sys.base_prefix) / 'DLLs' / name]
    runtime = next((p for p in candidates if p.exists()), None)
    if runtime is None:
        raise RuntimeError(f'Hiányzó hivatalos Python-runtime: {name}')
    vc[name] = str(runtime)
required_vc = {'msvcp140.dll', 'vcruntime140.dll', 'vcruntime140_1.dll'}
if not required_vc.issubset(vc):
    raise RuntimeError('Hiányos PySide2 VC-runtime csomag.')
cleaned = []
for dest, source, kind in a.binaries:
    name = Path(dest).name.lower()
    if name == 'ucrtbase.dll' or name.startswith('api-ms-win-crt-'):
        continue  # Windows 10 saját UCRT-je; nem a runner új rendszerfájljai.
    cleaned.append((dest, vc.get(name, source), kind))
# A DLL-csere újabb függőséget is hozhat (pl. a régi MSVCP140 -> CONCRT140).
# Az Analysis már lefutott, ezért a teljes rögzített VC-készletet expliciten
# is hozzáadjuk az alkalmazás gyökeréhez, nem hagyatkozunk a runner készletére.
for name, source in vc.items():
    if not any(Path(dest).name.lower() == name and Path(dest).parent == Path('.') for dest, _, _ in cleaned):
        cleaned.append((Path(source).name, source, 'BINARY'))
a.binaries = cleaned
pyz = PYZ(a.pure)
exe = EXE(pyz, a.scripts, [], exclude_binaries=True, name=app_name,
          debug=False, strip=False, upx=False, console=False, icon='src/edpd/assets/edpd.ico',
          version=version_info)
coll = COLLECT(exe, a.binaries, a.datas, strip=False, upx=False, name=app_name)
