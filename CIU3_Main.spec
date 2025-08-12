# -*- mode: python -*-

import os
import sklearn
import PyQt5
import sklearn.utils._repr_html

block_cipher = None

sklearn_dll = os.path.join(
    os.path.dirname(sklearn.__file__), ".libs", "vcomp140.dll"
)

system_root = os.environ.get('SystemRoot')
msvcp_dll = (
    os.path.join(system_root, 'System32', 'msvcp140.dll')
    if system_root
    else None
)
qt_bin = os.path.join(os.path.dirname(PyQt5.__file__), "Qt5", "bin")
estimator_css = os.path.join(
    os.path.dirname(sklearn.utils._repr_html.__file__), "estimator.css"
)

params_css = os.path.join(
    os.path.dirname(sklearn.utils._repr_html.__file__), "params.css"
)
estimator_js = os.path.join(
    os.path.dirname(sklearn.utils._repr_html.__file__), "estimator.js"
)

b = []
if os.path.exists(sklearn_dll):
    b.append((sklearn_dll, os.path.join("sklearn", ".libs")))
if msvcp_dll and os.path.exists(msvcp_dll):
    b.append((msvcp_dll, '.'))

resource_files = [
    ('UI/*', '.png'),
    ('UI/*', 'UI'),
    ('tooltips.txt', '.'),
]
if os.path.exists(qt_bin):
    resource_files.append(
        (os.path.join(qt_bin, '*'), os.path.join('PyQt5', 'Qt5', 'bin'))
    )
resource_files.extend(
    [
        (estimator_css, os.path.join('sklearn', 'utils', '_repr_html')),
        (params_css, os.path.join('sklearn', 'utils', '_repr_html')),
        (estimator_js, os.path.join('sklearn', 'utils', '_repr_html')),
        (os.path.join('Agilent_Extractor', '*'), 'Agilent_Extractor'),
        (
            os.path.join('Breuker_Extractor', 'omni', 'tdfExtract_v2.1.exe'),
            os.path.join('Breuker_Extractor', 'omni'),
        ),
    ]
)

a = Analysis(['CIU2_Main.py'],
             pathex=[os.path.abspath('.'), qt_bin],
             binaries=b,
             datas=resource_files,
             hiddenimports=[],
             hookspath=['./extra_hooks'],
             runtime_hooks=[],
             excludes=[],
             win_no_prefer_redirects=False,
             win_private_assemblies=False,
             cipher=block_cipher)
pyz = PYZ(a.pure, a.zipped_data,
             cipher=block_cipher)
exe = EXE(pyz,
          a.scripts,
          exclude_binaries=True,
          name='CIU2_Main',
          debug=False,
          strip=False,
          upx=True,
          icon='CIUSuite3_win10.ico',
          console=True)
coll = COLLECT(exe,
               a.binaries,
               a.zipfiles,
               a.datas,
               strip=False,
               upx=True,
               name='CIU3_Main')
