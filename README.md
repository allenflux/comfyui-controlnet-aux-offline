<h1 align="center"><img width="100%" src="docs-cn/art/header.svg" alt="ControlNet Aux · 从参考图提取边缘与姿态控制图"></h1>

<p align="center"><a href="#catalog"><img src="docs-cn/art/catalog.svg" alt="节点索引" width="144"></a>　<a href="#install"><img src="docs-cn/art/setup.svg" alt="安装指南" width="144"></a>　<a href="https://github.com/allenflux/comfyui-workflow-checks/blob/main/workflows/164-aux-canny.json"><img src="docs-cn/art/example.svg" alt="示例工作流" width="144"></a></p>

把参考图转换成 ControlNet 所需的控制图，包括边缘、线稿、深度、法线和人体姿态。可先在 AIO 预处理器中对比结果，再把选定的控制图接入对应的 ControlNet。

## 使用示例

![载入参考照片 → 选择边缘检测 → 调整预处理分辨率 → 将边缘图送入控制模型](docs-cn/art/workflow.svg)

<a name="install"></a>

## 安装与定位

接口参考版本 **1.2.0**　·　**57** 个节点　·　部署基线 **Linux x86_64 / Python 3.12 / ComfyUI 0.48.1**

配置好对应的 Registry 后，执行以下命令。`--no-deps` 会跳过依赖安装，运行时使用镜像和包内提供的依赖。

```bash
comfy node install comfyui-controlnet-aux-offline@1.2.0 --mode local --no-deps --exit-on-fail
```

重启 ComfyUI 后，在画布上双击并搜索 **AIO Aux Preprocessor**。导入 API 工作流时，用下表中的 `class_type` 核对节点标识。

<a name="catalog"></a>

## 节点索引

点击节点名查看接线图。实线表示必填输入或输出，虚线表示可选输入。`COMBO` 表示下拉选择。端口较多时，图中每组展示前四项，完整顺序见图下方的表格。

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [AIO Aux Preprocessor](docs-cn/ports-01.md#node-1) | `AIO_Preprocessor` | 1 / 2 | `IMAGE` |
| [ControlNetAuxSimpleAddText](docs-cn/ports-01.md#node-2) | `ControlNetAuxSimpleAddText` | 2 / 0 | `IMAGE` |
| [Enchance And Resize Hint Images](docs-cn/ports-01.md#node-3) | `HintImageEnchance` | 4 / 0 | `IMAGE` |
| [Execute All ControlNet Preprocessors](docs-cn/ports-01.md#node-4) | `ExecuteAllControlNetPreprocessors` | 1 / 1 | `IMAGE` |
| [Generation Resolution From Image](docs-cn/ports-01.md#node-5) | `ImageGenResolutionFromImage` | 1 / 0 | `INT` |
| [Generation Resolution From Latent](docs-cn/ports-01.md#node-6) | `ImageGenResolutionFromLatent` | 1 / 0 | `INT` |
| [Pixel Perfect Resolution](docs-cn/ports-01.md#node-7) | `PixelPerfectResolution` | 4 / 0 | `INT` |
| [Preprocessor Selector](docs-cn/ports-01.md#node-8) | `ControlNetPreprocessorSelector` | 1 / 0 | `COMBO` |
| [DensePose Estimator](docs-cn/ports-01.md#node-9) | `DensePosePreprocessor` | 1 / 3 | `IMAGE` |
| [MediaPipe Face Mesh](docs-cn/ports-01.md#node-10) | `MediaPipe-FaceMeshPreprocessor` | 1 / 3 | `IMAGE` |
| [OpenPose Pose](docs-cn/ports-02.md#node-11) | `OpenposePreprocessor` | 1 / 5 | `IMAGE` · `POSE_KEYPOINT` |
| [Anime Lineart](docs-cn/ports-02.md#node-12) | `AnimeLineArtPreprocessor` | 1 / 1 | `IMAGE` |
| [AnyLine Lineart](docs-cn/ports-02.md#node-13) | `AnyLineArtPreprocessor_aux` | 1 / 6 | `IMAGE` |
| [Binary Lines](docs-cn/ports-02.md#node-14) | `BinaryPreprocessor` | 1 / 2 | `IMAGE` |
| [Canny Edge](docs-cn/ports-02.md#node-15) | `CannyEdgePreprocessor` | 1 / 3 | `IMAGE` |
| [Diffusion Edge (batch size ↑ =&gt; speed ↑, VRAM ↑)](docs-cn/ports-02.md#node-16) | `DiffusionEdge_Preprocessor` | 1 / 3 | `IMAGE` |
| [Fake Scribble Lines (aka scribble\_hed)](docs-cn/ports-02.md#node-17) | `FakeScribblePreprocessor` | 1 / 2 | `IMAGE` |
| [HED Soft-Edge Lines](docs-cn/ports-02.md#node-18) | `HEDPreprocessor` | 1 / 2 | `IMAGE` |
| [M-LSD Lines](docs-cn/ports-02.md#node-19) | `M-LSDPreprocessor` | 1 / 3 | `IMAGE` |
| [Manga Lineart (aka lineart\_anime\_denoise)](docs-cn/ports-02.md#node-20) | `Manga2Anime_LineArt_Preprocessor` | 1 / 1 | `IMAGE` |
| [PiDiNet Soft-Edge Lines](docs-cn/ports-03.md#node-21) | `PiDiNetPreprocessor` | 1 / 2 | `IMAGE` |
| [PyraCanny](docs-cn/ports-03.md#node-22) | `PyraCannyPreprocessor` | 1 / 3 | `IMAGE` |
| [Realistic Lineart](docs-cn/ports-03.md#node-23) | `LineArtPreprocessor` | 1 / 2 | `IMAGE` |
| [Scribble Lines](docs-cn/ports-03.md#node-24) | `ScribblePreprocessor` | 1 / 1 | `IMAGE` |
| [Scribble PiDiNet Lines](docs-cn/ports-03.md#node-25) | `Scribble_PiDiNet_Preprocessor` | 1 / 2 | `IMAGE` |
| [Scribble XDoG Lines](docs-cn/ports-03.md#node-26) | `Scribble_XDoG_Preprocessor` | 1 / 2 | `IMAGE` |
| [Standard Lineart](docs-cn/ports-03.md#node-27) | `LineartStandardPreprocessor` | 1 / 3 | `IMAGE` |
| [TEEDPreprocessor](docs-cn/ports-03.md#node-28) | `TEEDPreprocessor` | 1 / 2 | `IMAGE` |
| [BAE Normal Map](docs-cn/ports-03.md#node-29) | `BAE-NormalMapPreprocessor` | 1 / 1 | `IMAGE` |
| [Depth Anything](docs-cn/ports-03.md#node-30) | `DepthAnythingPreprocessor` | 1 / 2 | `IMAGE` |
| [Depth Anything V2 - Relative](docs-cn/ports-04.md#node-31) | `DepthAnythingV2Preprocessor` | 1 / 2 | `IMAGE` |
| [DSINE Normal Map](docs-cn/ports-04.md#node-32) | `DSINE-NormalMapPreprocessor` | 1 / 3 | `IMAGE` |
| [LeReS Depth Map (enable boost for leres++)](docs-cn/ports-04.md#node-33) | `LeReS-DepthMapPreprocessor` | 1 / 4 | `IMAGE` |
| [MeshGraphormer Hand Refiner](docs-cn/ports-04.md#node-34) | `MeshGraphormer-DepthMapPreprocessor` | 1 / 7 | `IMAGE` · `MASK` |
| [MeshGraphormer Hand Refiner With External Detector](docs-cn/ports-04.md#node-35) | `MeshGraphormer+ImpactDetector-DepthMapPreprocessor` | 2 / 9 | `IMAGE` · `MASK` |
| [Metric3D Depth Map](docs-cn/ports-04.md#node-36) | `Metric3D-DepthMapPreprocessor` | 1 / 4 | `IMAGE` |
| [Metric3D Normal Map](docs-cn/ports-04.md#node-37) | `Metric3D-NormalMapPreprocessor` | 1 / 4 | `IMAGE` |
| [MiDaS Depth Map](docs-cn/ports-04.md#node-38) | `MiDaS-DepthMapPreprocessor` | 1 / 3 | `IMAGE` |
| [MiDaS Normal Map](docs-cn/ports-04.md#node-39) | `MiDaS-NormalMapPreprocessor` | 1 / 3 | `IMAGE` |
| [Zoe Depth Anything](docs-cn/ports-04.md#node-40) | `Zoe_DepthAnythingPreprocessor` | 1 / 2 | `IMAGE` |
| [Zoe Depth Map](docs-cn/ports-05.md#node-41) | `Zoe-DepthMapPreprocessor` | 1 / 1 | `IMAGE` |
| [Mask Optical Flow (DragNUWA)](docs-cn/ports-05.md#node-42) | `MaskOptFlow` | 2 / 0 | `OPTICAL_FLOW` · `IMAGE` |
| [Unimatch Optical Flow](docs-cn/ports-05.md#node-43) | `Unimatch_OptFlowPreprocessor` | 4 / 0 | `OPTICAL_FLOW` · `IMAGE` |
| [Image Intensity](docs-cn/ports-05.md#node-44) | `ImageIntensityDetector` | 1 / 2 | `IMAGE` |
| [Image Luminance](docs-cn/ports-05.md#node-45) | `ImageLuminanceDetector` | 1 / 2 | `IMAGE` |
| [Anime Face Segmentor](docs-cn/ports-05.md#node-46) | `AnimeFace_SemSegPreprocessor` | 1 / 2 | `IMAGE` · `MASK` |
| [OneFormer ADE20K Segmentor](docs-cn/ports-05.md#node-47) | `OneFormer-ADE20K-SemSegPreprocessor` | 1 / 1 | `IMAGE` |
| [OneFormer COCO Segmentor](docs-cn/ports-05.md#node-48) | `OneFormer-COCO-SemSegPreprocessor` | 1 / 1 | `IMAGE` |
| [Semantic Segmentor (legacy, alias for UniFormer)](docs-cn/ports-05.md#node-49) | `SemSegPreprocessor` | 1 / 1 | `IMAGE` |
| [UniFormer Segmentor](docs-cn/ports-05.md#node-50) | `UniFormer-SemSegPreprocessor` | 1 / 1 | `IMAGE` |
| [Color Pallete](docs-cn/ports-06.md#node-51) | `ColorPreprocessor` | 1 / 1 | `IMAGE` |
| [Content Shuffle](docs-cn/ports-06.md#node-52) | `ShufflePreprocessor` | 1 / 2 | `IMAGE` |
| [Inpaint Preprocessor](docs-cn/ports-06.md#node-53) | `InpaintPreprocessor` | 2 / 1 | `IMAGE` |
| [SAM Segmentor](docs-cn/ports-06.md#node-54) | `SAMPreprocessor` | 1 / 1 | `IMAGE` |
| [Tile](docs-cn/ports-06.md#node-55) | `TilePreprocessor` | 1 / 2 | `IMAGE` |
| [TTPlanet Tile GuidedFilter](docs-cn/ports-06.md#node-56) | `TTPlanet_TileGF_Preprocessor` | 1 / 5 | `IMAGE` |
| [TTPlanet Tile Simple](docs-cn/ports-06.md#node-57) | `TTPlanet_TileSimple_Preprocessor` | 1 / 2 | `IMAGE` |

## 参考资料

[打包说明](PACKAGING.md)　 / 　[许可协议](LICENSE.txt)　 / 　[原版说明](#original)

<a name="original"></a>

## 原版说明

<details>
<summary>展开查看原有文档、来源与版本说明</summary>

# comfyui-controlnet-aux-offline

Offline-ready, memory-guarded repackaging of [comfyui_controlnet_aux](https://github.com/Fannovel16/comfyui_controlnet_aux) (`unknown`) for air-gapped ComfyUI deployments and memory-bounded containers.

## Offline & Stability Hardening

- **Preflight RAM/VRAM OOM protection (`_offline_memory.py`)**: Guards large (`>= 64 MiB`) tensor allocations, concatenations, upscales, and batch repeats inside ComfyUI node classes (`13` guarded call sites) via ComfyUI's `comfy.memory_management.check_cpu_allocation` (with cgroup v2/v1 fallback) and GPU free VRAM budget.
- **Zero startup/runtime pip installs**: Removed `install.py` / `requirements.txt` (`dependencies = []` in `pyproject.toml`) and neutralized `0` runtime pip call(s).
- **Offline-first model loading**: Enforced signature-safe `local_files_only=True` on `60` HuggingFace loader/download call(s) (overridable with `COMFYUI_OFFLINE_ALLOW_DOWNLOAD=1`).
- **CPU-only & headless safety**: Guarded `9` `torch.cuda.empty_cache()` call(s) and `0` top-level `PromptServer.instance` reference(s).
- **Local static assets**: all local / no remote runtime assets; stripped `0` remote `<img>` tag(s) from node descriptions.
- **Built-in offline fallbacks**: none required.


</details>
