# comfyui\_controlnet\_aux · 接线图册

[返回节点索引](../README.md#catalog)　·　[下一页](ports-02.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [AIO Aux Preprocessor](#node-1) | `AIO_Preprocessor` | 1 / 2 | `IMAGE` |
| [ControlNetAuxSimpleAddText](#node-2) | `ControlNetAuxSimpleAddText` | 2 / 0 | `IMAGE` |
| [Enchance And Resize Hint Images](#node-3) | `HintImageEnchance` | 4 / 0 | `IMAGE` |
| [Execute All ControlNet Preprocessors](#node-4) | `ExecuteAllControlNetPreprocessors` | 1 / 1 | `IMAGE` |
| [Generation Resolution From Image](#node-5) | `ImageGenResolutionFromImage` | 1 / 0 | `INT` |
| [Generation Resolution From Latent](#node-6) | `ImageGenResolutionFromLatent` | 1 / 0 | `INT` |
| [Pixel Perfect Resolution](#node-7) | `PixelPerfectResolution` | 4 / 0 | `INT` |
| [Preprocessor Selector](#node-8) | `ControlNetPreprocessorSelector` | 1 / 0 | `COMBO` |
| [DensePose Estimator](#node-9) | `DensePosePreprocessor` | 1 / 3 | `IMAGE` |
| [MediaPipe Face Mesh](#node-10) | `MediaPipe-FaceMeshPreprocessor` | 1 / 3 | `IMAGE` |

<a name="node-1"></a>

### AIO Aux Preprocessor

工作流标识 `AIO_Preprocessor`　·　菜单 `ControlNet Preprocessors`

```mermaid
flowchart LR
    N["AIO Aux Preprocessor"]
    A["image · IMAGE"] -->|必填| N
    B["preprocessor · COMBO<br/>resolution · INT"] -->|可选| N
    N -->|输出| Z["IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 可选 | `preprocessor` | `COMBO` | 下拉选项 |
| 可选 | `resolution` | `INT` | 64 ～ 16384 |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |

<a name="node-2"></a>

### ControlNetAuxSimpleAddText

工作流标识 `ControlNetAuxSimpleAddText`　·　菜单 `ControlNet Preprocessors`

```mermaid
flowchart LR
    N["ControlNetAuxSimpleAddText"]
    A["image · IMAGE<br/>text · STRING"] -->|必填| N
    N -->|输出| Z["IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `text` | `STRING` | 文本 |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |

<a name="node-3"></a>

### Enchance And Resize Hint Images

工作流标识 `HintImageEnchance`　·　菜单 `ControlNet Preprocessors`

```mermaid
flowchart LR
    N["Enchance And Resize Hint Images"]
    A["hint_image · IMAGE<br/>image_gen_width · INT<br/>image_gen_height · INT<br/>resize_mode · COMBO"] -->|必填| N
    N -->|输出| Z["IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `hint_image` | `IMAGE` | 图像批次 |
| 必填 | `image_gen_width` | `INT` | 64 ～ 8192 |
| 必填 | `image_gen_height` | `INT` | 64 ～ 8192 |
| 必填 | `resize_mode` | `COMBO` | 下拉选项 |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |

<a name="node-4"></a>

### Execute All ControlNet Preprocessors

工作流标识 `ExecuteAllControlNetPreprocessors`　·　菜单 `ControlNet Preprocessors`

```mermaid
flowchart LR
    N["Execute All ControlNet Preprocessors"]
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

<a name="node-5"></a>

### Generation Resolution From Image

工作流标识 `ImageGenResolutionFromImage`　·　菜单 `ControlNet Preprocessors`

```mermaid
flowchart LR
    N["Generation Resolution From Image"]
    A["image · IMAGE"] -->|必填| N
    N -->|输出| Z["IMAGE_GEN_WIDTH (INT) · INT<br/>IMAGE_GEN_HEIGHT (INT) · INT"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 输出 1 | `IMAGE_GEN_WIDTH (INT)` | `INT` | 整数 |
| 输出 2 | `IMAGE_GEN_HEIGHT (INT)` | `INT` | 整数 |

<a name="node-6"></a>

### Generation Resolution From Latent

工作流标识 `ImageGenResolutionFromLatent`　·　菜单 `ControlNet Preprocessors`

```mermaid
flowchart LR
    N["Generation Resolution From Latent"]
    A["latent · LATENT"] -->|必填| N
    N -->|输出| Z["IMAGE_GEN_WIDTH (INT) · INT<br/>IMAGE_GEN_HEIGHT (INT) · INT"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `latent` | `LATENT` | 潜空间样本 |
| 输出 1 | `IMAGE_GEN_WIDTH (INT)` | `INT` | 整数 |
| 输出 2 | `IMAGE_GEN_HEIGHT (INT)` | `INT` | 整数 |

<a name="node-7"></a>

### Pixel Perfect Resolution

工作流标识 `PixelPerfectResolution`　·　菜单 `ControlNet Preprocessors`

```mermaid
flowchart LR
    N["Pixel Perfect Resolution"]
    A["original_image · IMAGE<br/>image_gen_width · INT<br/>image_gen_height · INT<br/>resize_mode · COMBO"] -->|必填| N
    N -->|输出| Z["RESOLUTION (INT) · INT"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `original_image` | `IMAGE` | 图像批次 |
| 必填 | `image_gen_width` | `INT` | 64 ～ 8192 |
| 必填 | `image_gen_height` | `INT` | 64 ～ 8192 |
| 必填 | `resize_mode` | `COMBO` | 下拉选项 |
| 输出 1 | `RESOLUTION (INT)` | `INT` | 整数 |

<a name="node-8"></a>

### Preprocessor Selector

工作流标识 `ControlNetPreprocessorSelector`　·　菜单 `ControlNet Preprocessors`

```mermaid
flowchart LR
    N["Preprocessor Selector"]
    A["preprocessor · COMBO"] -->|必填| N
    N -->|输出| Z["preprocessor · COMBO"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `preprocessor` | `COMBO` | 下拉选项 |
| 输出 1 | `preprocessor` | `COMBO` | 下拉选项 |

<a name="node-9"></a>

### DensePose Estimator

工作流标识 `DensePosePreprocessor`　·　菜单 `ControlNet Preprocessors/Faces and Poses Estimators`

```mermaid
flowchart LR
    N["DensePose Estimator"]
    A["image · IMAGE"] -->|必填| N
    B["model · COMBO<br/>cmap · COMBO<br/>resolution · INT"] -->|可选| N
    N -->|输出| Z["IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 可选 | `model` | `COMBO` | 下拉选项 |
| 可选 | `cmap` | `COMBO` | 下拉选项 |
| 可选 | `resolution` | `INT` | 64 ～ 16384 |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |

<a name="node-10"></a>

### MediaPipe Face Mesh

工作流标识 `MediaPipe-FaceMeshPreprocessor`　·　菜单 `ControlNet Preprocessors/Faces and Poses Estimators`

```mermaid
flowchart LR
    N["MediaPipe Face Mesh"]
    A["image · IMAGE"] -->|必填| N
    B["max_faces · INT<br/>min_confidence · FLOAT<br/>resolution · INT"] -->|可选| N
    N -->|输出| Z["IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 可选 | `max_faces` | `INT` | 1 ～ 50 |
| 可选 | `min_confidence` | `FLOAT` | 0.1 ～ 1 |
| 可选 | `resolution` | `INT` | 64 ～ 16384 |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |

[返回节点索引](../README.md#catalog)　·　[下一页](ports-02.md)
