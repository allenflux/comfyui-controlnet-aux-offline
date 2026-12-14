# comfyui\_controlnet\_aux · 接线图册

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

```mermaid
flowchart LR
    N["Zoe Depth Map"]
    A["image · IMAGE"] -->|必填| N
    B["resolution · INT"] -->|可选| N
    N -->|输出| Z["IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 可选 | `resolution` | `INT` | 64 ～ 16384 |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |

<a name="node-42"></a>

### Mask Optical Flow (DragNUWA)

工作流标识 `MaskOptFlow`　·　菜单 `ControlNet Preprocessors/Optical Flow`

```mermaid
flowchart LR
    N["Mask Optical Flow (DragNUWA)"]
    A["optical_flow · OPTICAL_FLOW<br/>mask · MASK"] -->|必填| N
    N -->|输出| Z["OPTICAL_FLOW<br/>PREVIEW_IMAGE · IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `optical_flow` | `OPTICAL_FLOW` | — |
| 必填 | `mask` | `MASK` | 遮罩 |
| 输出 1 | `OPTICAL_FLOW` | `OPTICAL_FLOW` | — |
| 输出 2 | `PREVIEW_IMAGE` | `IMAGE` | 图像批次 |

<a name="node-43"></a>

### Unimatch Optical Flow

工作流标识 `Unimatch_OptFlowPreprocessor`　·　菜单 `ControlNet Preprocessors/Optical Flow`

```mermaid
flowchart LR
    N["Unimatch Optical Flow"]
    A["image · IMAGE<br/>ckpt_name · COMBO<br/>backward_flow · BOOLEAN<br/>bidirectional_flow · BOOLEAN"] -->|必填| N
    N -->|输出| Z["OPTICAL_FLOW<br/>PREVIEW_IMAGE · IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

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

```mermaid
flowchart LR
    N["Image Intensity"]
    A["image · IMAGE"] -->|必填| N
    B["gamma_correction · FLOAT<br/>resolution · INT"] -->|可选| N
    N -->|输出| Z["IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 可选 | `gamma_correction` | `FLOAT` | 0.1 ～ 2.0 |
| 可选 | `resolution` | `INT` | 64 ～ 16384 |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |

<a name="node-45"></a>

### Image Luminance

工作流标识 `ImageLuminanceDetector`　·　菜单 `ControlNet Preprocessors/Recolor`

```mermaid
flowchart LR
    N["Image Luminance"]
    A["image · IMAGE"] -->|必填| N
    B["gamma_correction · FLOAT<br/>resolution · INT"] -->|可选| N
    N -->|输出| Z["IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 可选 | `gamma_correction` | `FLOAT` | 0.1 ～ 2.0 |
| 可选 | `resolution` | `INT` | 64 ～ 16384 |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |

<a name="node-46"></a>

### Anime Face Segmentor

工作流标识 `AnimeFace_SemSegPreprocessor`　·　菜单 `ControlNet Preprocessors/Semantic Segmentation`

```mermaid
flowchart LR
    N["Anime Face Segmentor"]
    A["image · IMAGE"] -->|必填| N
    B["remove_background_using_abg · BOOLEAN<br/>resolution · INT"] -->|可选| N
    N -->|输出| Z["IMAGE<br/>ABG_CHARACTER_MASK (MASK) · MASK"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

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

```mermaid
flowchart LR
    N["OneFormer ADE20K Segmentor"]
    A["image · IMAGE"] -->|必填| N
    B["resolution · INT"] -->|可选| N
    N -->|输出| Z["IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 可选 | `resolution` | `INT` | 64 ～ 16384 |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |

<a name="node-48"></a>

### OneFormer COCO Segmentor

工作流标识 `OneFormer-COCO-SemSegPreprocessor`　·　菜单 `ControlNet Preprocessors/Semantic Segmentation`

```mermaid
flowchart LR
    N["OneFormer COCO Segmentor"]
    A["image · IMAGE"] -->|必填| N
    B["resolution · INT"] -->|可选| N
    N -->|输出| Z["IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 可选 | `resolution` | `INT` | 64 ～ 16384 |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |

<a name="node-49"></a>

### Semantic Segmentor (legacy, alias for UniFormer)

工作流标识 `SemSegPreprocessor`　·　菜单 `ControlNet Preprocessors/Semantic Segmentation`

```mermaid
flowchart LR
    N["Semantic Segmentor (legacy  alias for UniFormer)"]
    A["image · IMAGE"] -->|必填| N
    B["resolution · INT"] -->|可选| N
    N -->|输出| Z["IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 可选 | `resolution` | `INT` | 64 ～ 16384 |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |

<a name="node-50"></a>

### UniFormer Segmentor

工作流标识 `UniFormer-SemSegPreprocessor`　·　菜单 `ControlNet Preprocessors/Semantic Segmentation`

```mermaid
flowchart LR
    N["UniFormer Segmentor"]
    A["image · IMAGE"] -->|必填| N
    B["resolution · INT"] -->|可选| N
    N -->|输出| Z["IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 可选 | `resolution` | `INT` | 64 ～ 16384 |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |

[返回节点索引](../README.md#catalog)　·　[上一页](ports-04.md)　·　[下一页](ports-06.md)
