# ControlNet Aux · 接线图册

[返回节点索引](../README.md#catalog)　·　[上一页](ports-04.md)　·　[下一页](ports-06.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [Zoe Depth Map](#node-41) | `Zoe-DepthMapPreprocessor` | 1 / 1 | `IMAGE` |
| [Mask Optical Flow (DragNUWA)](#node-42) | `MaskOptFlow` | 2 / 0 | `OPTICAL_FLOW` · `IMAGE` |
| [Unimatch Optical Flow](#node-43) | `Unimatch_OptFlowPreprocessor` | 4 / 0 | `OPTICAL_FLOW` · `IMAGE` |
| [Image Intensity](#node-44) | `ImageIntensityDetector` | 1 / 2 | `IMAGE` |
| [Image Luminance](#node-45) | `ImageLuminanceDetector` | 1 / 2 | `IMAGE` |
| [Anime Face Segmentor](#node-46) | `AnimeFace_SemSegPreprocessor` | 1 / 2 | `IMAGE` · `MASK` |
| [OneFormer ADE20K Segmentor](#node-47) | `OneFormer-ADE20K-SemSegPreprocessor` | 1 / 1 | `IMAGE` |
| [OneFormer COCO Segmentor](#node-48) | `OneFormer-COCO-SemSegPreprocessor` | 1 / 1 | `IMAGE` |
| [Semantic Segmentor (legacy, alias for UniFormer)](#node-49) | `SemSegPreprocessor` | 1 / 1 | `IMAGE` |
| [UniFormer Segmentor](#node-50) | `UniFormer-SemSegPreprocessor` | 1 / 1 | `IMAGE` |

<a name="node-41"></a>

### Zoe Depth Map

工作流标识 `Zoe-DepthMapPreprocessor`　·　菜单 `ControlNet Preprocessors/Normal and Depth Estimators`

![Zoe Depth Map · 接线图](art/node-041.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 可选 | `resolution` | `INT` | 64 ～ 16384 |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |

<a name="node-42"></a>

### Mask Optical Flow (DragNUWA)

工作流标识 `MaskOptFlow`　·　菜单 `ControlNet Preprocessors/Optical Flow`

![Mask Optical Flow (DragNUWA) · 接线图](art/node-042.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `optical_flow` | `OPTICAL_FLOW` | — |
| 必填 | `mask` | `MASK` | 遮罩 |
| 输出 1 | `OPTICAL_FLOW` | `OPTICAL_FLOW` | — |
| 输出 2 | `PREVIEW_IMAGE` | `IMAGE` | 图像批次 |

<a name="node-43"></a>

### Unimatch Optical Flow

工作流标识 `Unimatch_OptFlowPreprocessor`　·　菜单 `ControlNet Preprocessors/Optical Flow`

![Unimatch Optical Flow · 接线图](art/node-043.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `ckpt_name` | `COMBO` | 下拉选项 |
| 必填 | `backward_flow` | `BOOLEAN` | 布尔值 |
| 必填 | `bidirectional_flow` | `BOOLEAN` | 布尔值 |
| 输出 1 | `OPTICAL_FLOW` | `OPTICAL_FLOW` | — |
| 输出 2 | `PREVIEW_IMAGE` | `IMAGE` | 图像批次 |

<a name="node-44"></a>

### Image Intensity

工作流标识 `ImageIntensityDetector`　·　菜单 `ControlNet Preprocessors/Recolor`

![Image Intensity · 接线图](art/node-044.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 可选 | `gamma_correction` | `FLOAT` | 0.1 ～ 2.0 |
| 可选 | `resolution` | `INT` | 64 ～ 16384 |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |

<a name="node-45"></a>

### Image Luminance

工作流标识 `ImageLuminanceDetector`　·　菜单 `ControlNet Preprocessors/Recolor`

![Image Luminance · 接线图](art/node-045.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 可选 | `gamma_correction` | `FLOAT` | 0.1 ～ 2.0 |
| 可选 | `resolution` | `INT` | 64 ～ 16384 |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |

<a name="node-46"></a>

### Anime Face Segmentor

工作流标识 `AnimeFace_SemSegPreprocessor`　·　菜单 `ControlNet Preprocessors/Semantic Segmentation`

![Anime Face Segmentor · 接线图](art/node-046.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 可选 | `remove_background_using_abg` | `BOOLEAN` | 布尔值 |
| 可选 | `resolution` | `INT` | 512 ～ 512 |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |
| 输出 2 | `ABG_CHARACTER_MASK (MASK)` | `MASK` | 遮罩 |

<a name="node-47"></a>

### OneFormer ADE20K Segmentor

工作流标识 `OneFormer-ADE20K-SemSegPreprocessor`　·　菜单 `ControlNet Preprocessors/Semantic Segmentation`

![OneFormer ADE20K Segmentor · 接线图](art/node-047.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 可选 | `resolution` | `INT` | 64 ～ 16384 |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |

<a name="node-48"></a>

### OneFormer COCO Segmentor

工作流标识 `OneFormer-COCO-SemSegPreprocessor`　·　菜单 `ControlNet Preprocessors/Semantic Segmentation`

![OneFormer COCO Segmentor · 接线图](art/node-048.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 可选 | `resolution` | `INT` | 64 ～ 16384 |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |

<a name="node-49"></a>

### Semantic Segmentor (legacy, alias for UniFormer)

工作流标识 `SemSegPreprocessor`　·　菜单 `ControlNet Preprocessors/Semantic Segmentation`

![Semantic Segmentor (legacy, alias for UniFormer) · 接线图](art/node-049.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 可选 | `resolution` | `INT` | 64 ～ 16384 |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |

<a name="node-50"></a>

### UniFormer Segmentor

工作流标识 `UniFormer-SemSegPreprocessor`　·　菜单 `ControlNet Preprocessors/Semantic Segmentation`

![UniFormer Segmentor · 接线图](art/node-050.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 可选 | `resolution` | `INT` | 64 ～ 16384 |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |

[返回节点索引](../README.md#catalog)　·　[上一页](ports-04.md)　·　[下一页](ports-06.md)
