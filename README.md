# ControlNet Aux

简体中文 · [English](README.en.md)

## 简介

把参考图转换成 ControlNet 所需的控制图，包括边缘、线稿、深度、法线和人体姿态。

**主要功能**

- 从照片提取边缘、线稿、法线与深度图
- 提供人体姿态与语义分割预处理器
- 在同一节点切换预处理器和输出分辨率

<a name="catalog"></a>

[查看全部 57 个节点及接线图](docs-cn/nodes.md)

## 示例

<details>
<summary>提取参考图的边缘轮廓</summary>

以同一张参考图对比边缘、线稿、深度和姿态预处理结果。使用边缘检测时，可先调节分辨率，确认需要的轮廓后再接入对应的 ControlNet。

相关节点　[AIO Aux Preprocessor](docs-cn/ports-01.md#node-1)

![提取参考图的边缘轮廓](docs-cn/art/workflow.svg)

![AIO Aux Preprocessor 接线图](docs-cn/art/node-001.svg)

</details>

<details>
<summary>设置 Canny 双阈值</summary>

对纯色图执行 Canny 边缘检测，低阈值为 `40`，高阈值为 `120`。

示例节点　[Canny Edge](docs-cn/ports-02.md#node-15)

![设置 Canny 双阈值](docs-cn/art/node-015.svg)

</details>

## ComfyUI 工作流

[设置 Canny 双阈值 · API JSON](https://github.com/allenflux/comfyui-workflow-checks/blob/main/workflows/164-aux-canny.json)

预览图尺寸应为 `64 × 64` 像素。

<a name="install"></a>

## 安装

先安装 [ComfyUI](https://github.com/Comfy-Org/ComfyUI) 和 `comfy-cli`，将 CLI 指向提供此版本的 Registry。

```bash
comfy node install comfyui-controlnet-aux-offline@1.2.0 --mode local --no-deps --exit-on-fail
```

`--no-deps` 会跳过依赖安装，运行时使用镜像和包中已有的依赖。重启 ComfyUI 后，双击画布搜索 `AIO Aux Preprocessor`。

参考环境为 Linux x86_64、Python 3.12 和 ComfyUI 0.48.1。

---

[打包说明](PACKAGING.md) · [许可协议](LICENSE.txt)

<a name="original"></a>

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
