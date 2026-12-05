from pathlib import Path

from PyInstaller.utils.hooks import collect_all


project_root = Path(SPECPATH).resolve().parent
datas = []
binaries = []
hiddenimports = [
    "pythoncom",
    "pywintypes",
    "win32com",
    "win32com.client",
    "win32com.client.dynamic",
    "win32com.client.gencache",
]

# 旧版 CustomTkinter 界面（--legacy-ui）依赖 tkinter，而 tkinterdnd2 的打包钩子
# 需要可用的 tkinter 才能解析 Tcl 版本。当前默认界面是 WebView2，因此不再收集
# customtkinter / tkinterdnd2，并显式排除 tkinter，保证在无 tkinter 的构建环境可打包。
EXCLUDED_MODULES = ["pytest", "tkinter", "customtkinter", "tkinterdnd2"]

webview_datas, webview_binaries, webview_hiddenimports = collect_all(
    "webview"
)
datas += webview_datas
binaries += webview_binaries
hiddenimports += webview_hiddenimports
datas.append(
    (
        str(project_root / "frontend" / "dist"),
        "frontend",
    )
)

analysis = Analysis(
    [str(project_root / "app" / "main.py")],
    pathex=[str(project_root)],
    binaries=binaries,
    datas=datas,
    hiddenimports=hiddenimports,
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    excludes=EXCLUDED_MODULES,
    noarchive=False,
    optimize=1,
)
pyz = PYZ(analysis.pure)

executable = EXE(
    pyz,
    analysis.scripts,
    [],
    exclude_binaries=True,
    name="PS-Slice-Forge",
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=False,
    console=False,
    version=str(project_root / "packaging" / "version_info.txt"),
    icon=str(project_root / "packaging" / "assets" / "ps-slice-forge.ico"),
    disable_windowed_traceback=False,
    argv_emulation=False,
    target_arch=None,
    codesign_identity=None,
    entitlements_file=None,
)

application = COLLECT(
    executable,
    analysis.binaries,
    analysis.datas,
    strip=False,
    upx=False,
    upx_exclude=[],
    name="PS-Slice-Forge",
)
