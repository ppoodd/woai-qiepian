<p align="center">
  <img src="packaging/assets/woaiqiepian.svg" width="96" alt="我爱切片">
</p>

<h1 align="center">我爱切片｜PSD / PSB 高保真切片导出工具</h1>

<p align="center">
  面向 Windows 的 Photoshop 超长画布切片工具。保持原始宽度与画质，绕过旧导出流程的 8192 像素长边缩小限制。
</p>

> **本项目是 WENL 长卷的非官方衍生版本（非官方 Fork）**
>
> 原项目：[WenLiux/wenl-changjuan-psd-slice-exporter](https://github.com/WenLiux/wenl-changjuan-psd-slice-exporter)，
> 作者 **WenLiux**（Copyright © 2026 WenLiux）。本仓库由 [@ppoodd](https://github.com/ppoodd) 维护，
> 与原作者无隶属关系，也不代表其背书。
>
> 按原项目的品牌条款要求，本衍生版使用独立名称「我爱切片」（可执行文件 `WoAiQiePian.exe`），并已替换原 WENL 标志与图标。
> 源代码沿用原项目许可证 [PolyForm Noncommercial License 1.0.0](LICENSE)，
> 根目录 [NOTICE](NOTICE) 原样保留。**商业使用需向原作者取得书面授权。**
>
> 想要官方版本、官方构建或最新上游功能，请访问原项目。

## 下载

Windows 便携版（免安装，解压即用）发布在 GitHub Releases 页面：

- 最新发布页：<https://github.com/ppoodd/woai-qiepian/releases/latest>
- v0.4.0 直链：<https://github.com/ppoodd/woai-qiepian/releases/download/v0.4.0/WoAiQiePian-0.4.0-win64.zip>

解压后双击 `WoAiQiePian.exe`。运行依赖系统 WebView2 Runtime（Windows 10/11 一般已自带）。每个 Release 的说明里都附有对应压缩包的 SHA256，下载后可比对完整性。

需要自己构建请见 [构建 Windows 版本](#构建-windows-版本)。

## 本衍生版改了什么

在原项目 v0.3.3 基础上，本仓库的变化集中在导出行为上：

- **不再生成验证报告文件**：原导出会写入 `导出验证报告.json/.txt`，本版关闭该输出，校验仍在内存中执行。
- **新增「序号」命名规则**：文件名只保留两位补零序号（`01.png`、`02.jpg`），另外三种规则保持原样。
- **完整长图也遵循命名规则**：原版完整长图固定为 `源文件名_full_宽x高`，本版与其他命名规则一致。
- **输出目录名去掉自动后缀**：不再拼接 `_full_original`、`_slices_1440px` 等后缀，目录名即源文件名；重名自动递增 `_02`、`_03`。
- **新增「单张大小上限（KB）」**：切片模式下超限自动压缩 —— PNG 逐级提高压缩级别，JPEG 在 10～设定质量间二分查找最高达标质量；仍压不到上限的切片会单独报错，其余切片正常导出。
- **打包不再依赖 tkinter**：移除对旧版 Tk 界面的打包依赖，产物只含 WebView2 界面。

## 主要功能

- 读取 PSD 与 PSB 文件中的 Photoshop 切片。
- 按文件原始宽度导出，不再被强制缩小到 419px 等异常尺寸。
- 支持指定输出宽度，并保持全部切片的全局比例与坐标对齐。
- 支持不切片的完整长图导出：整张画布输出为一个 PNG 或 JPEG 文件。
- 支持单独选择需要导出的切片。
- 支持 PNG、JPEG、透明背景、JPEG 质量及颜色策略。
- 支持四种文件命名规则（序号 / 序号 + 尺寸 / 切片名 + 尺寸 / 序号 + 切片名 + 尺寸）。
- 支持「单张大小上限（KB）」自动压缩。
- 自动生成不冲突的输出目录，可选 ZIP 压缩。
- 提供导出前检查、进度、取消和导出后结果校验。
- 支持可选的 Photoshop 高保真回退模式。
- 支持文件选择和 PSD / PSB 原生拖拽读取。

## 使用方法

1. 自行构建后打开 `WoAiQiePian.exe`，或从源码运行 `python -m app.main`。
2. 将 PSD / PSB 文件拖入窗口，或点击“选择文件”。
3. 在“导出内容”中选择“切片导出”或“完整长图”。
4. 选择“原始宽度”或填写指定宽度。
5. 切片模式下选择需要导出的切片；完整长图模式会输出整张画布。
6. 选择格式、命名规则、单张大小上限（0 = 不限制）和输出目录，点击“开始导出”。
7. 完成后可直接打开输出目录查看结果。

## 文件与安全

- 文件仅在本机处理，不会上传到网络。
- 原始 PSD / PSB 以只读方式使用。
- 默认优先读取文件内嵌的合成图，不会自动启动 Photoshop。
- Photoshop 回退只会处理经过验证的系统临时副本，不覆盖原文件。
- 程序不会退出 Photoshop，也不会保存或关闭用户已经打开的文档。

## Photoshop 高保真回退

大多数文件无需 Photoshop 即可导出。如果内嵌合成图缺失或不满足安全条件，可在导出设置中启用 Photoshop 回退。

使用回退前请保存并关闭 Photoshop 中已经打开的文档。是否允许启动 Photoshop 属于单次授权，不会被永久保存。

## 命令行使用

保留原始尺寸：

```powershell
python scripts/export_original_size.py input.psd
python scripts/export_original_size.py input.psb --output-parent D:\Exports --zip
```

指定输出宽度：

```powershell
python scripts/export_slices.py input.psb --width 750
python scripts/export_slices.py input.psd --width 1440 --no-upscale
```

PNG 与 JPEG：

```powershell
python scripts/export_slices.py input.psd --width 1440 --format png
python scripts/export_slices.py input.psd --width 1440 --format jpeg
python scripts/export_slices.py input.psd --format jpeg `
  --jpeg-quality 100 --background "#F5F5F5" --color srgb
```

完整长图：

~~~powershell
python scripts/export_full_image.py input.psb --format png
python scripts/export_full_image.py input.psd --width 2160 --format jpeg --jpeg-quality 95 --background "#FFFFFF" --color srgb
~~~

## 从源码运行

```powershell
python -m pip install -r requirements.txt
cd frontend
npm.cmd install
npm.cmd run build
cd ..
python -m app.main
```

界面使用本地打包资源，正式客户端运行时不需要开发服务器或互联网连接。

## 构建 Windows 版本

```powershell
python -m venv .venv-release
.\.venv-release\Scripts\python.exe -m pip install -r requirements-build.txt
python scripts/build_icon.py
.\.venv-release\Scripts\python.exe -m PyInstaller --clean --noconfirm packaging\psd_slice_exporter.spec
```

构建结果：

```text
dist\WoAiQiePian\WoAiQiePian.exe
```

打包产物是便携版文件夹，必须整个目录一起分发，不能只拷 EXE。

## 设置目录

```text
%APPDATA%\WoAiQiePian\Exporter\settings.json
```

与上游 `%APPDATA%\WENL\Changjuan\settings.json` 相互独立。由于品牌目录已更换，首次启动会使用默认设置，需要重新选择一次命名规则与输出目录。

## 当前版本

当前版本：`v0.4.0`（基于上游 v0.3.3），已发布至 [Releases](https://github.com/ppoodd/woai-qiepian/releases/tag/v0.4.0)。

## 致谢

- 原作者 **WenLiux**，项目 [WENL 长卷](https://github.com/WenLiux/wenl-changjuan-psd-slice-exporter)。
- 上游依赖与第三方组件见 [第三方依赖声明](docs/legal/third-party-notices.md)。

## 许可证与品牌

本仓库源代码沿用原项目的 [PolyForm Noncommercial License 1.0.0](LICENSE)：允许非商业目的的使用、研究、修改和再分发；商业使用需事先取得书面授权，授权方为原作者 WenLiux。

- [LICENSE](LICENSE) 与 [NOTICE](NOTICE) 原样保留，未作修改（NOTICE 末尾追加了本衍生版的说明）。
- 原项目的商标与品牌资产条款见 [品牌资产说明](docs/legal/trademarks.md)，本版已按该条款更换项目名称并替换品牌标志。
- [商业使用说明](docs/legal/commercial-use.md) · [第三方依赖声明](docs/legal/third-party-notices.md)

## 项目文档

- [GitHub 发布清单](docs/GITHUB-PUBLISH.md)
- [贡献指南](CONTRIBUTING.md)
- [安全问题报告](SECURITY.md)
- [完整长图导出说明](docs/full-canvas-export.md)
- [文档导航](docs/README.md)

## 旧版命令行导出器

经过审查的旧版独立实现保留在：

```text
legacy/export_psd_slices_1440.py
```

运行方式：

```powershell
python legacy/export_psd_slices_1440.py input.psd output-folder
```
