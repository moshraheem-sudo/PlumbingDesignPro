# -*- mode: python ; coding: utf-8 -*-
import os
from PyInstaller.utils.hooks import collect_data_files

ROOT = os.path.abspath(os.path.join(SPECPATH, ".."))

datas = collect_data_files("pint") + [
    (os.path.join(ROOT, "data"), "data"),
]

a = Analysis(
    [os.path.join(ROOT, "main.py")],
    pathex=[ROOT],
    binaries=[],
    datas=datas,
    hiddenimports=["sqlalchemy.dialects.sqlite", "fluids", "pyqtgraph"],
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    excludes=[
        "torch", "transformers", "cv2", "PyQt5", "PyQt6", "tkinter",
        "uvicorn", "fastapi", "streamlit", "pyarrow", "diffusers",
        "accelerate", "peft", "onnx", "onnxruntime", "imageio_ffmpeg",
        "moviepy", "sympy", "IPython", "nbformat",
    ],
    noarchive=False,
)
pyz = PYZ(a.pure)
exe = EXE(
    pyz,
    a.scripts,
    [],
    exclude_binaries=True,
    name="PlumbingDesignPro",
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=True,
    console=False,
)
coll = COLLECT(
    exe,
    a.binaries,
    a.datas,
    strip=False,
    upx=True,
    upx_exclude=[],
    name="PlumbingDesignPro",
)
