# comfyui\_controlnet\_aux · 接线图册

[返回节点索引](../README.md#catalog)　·　[上一页](ports-03.md)　·　[下一页](ports-05.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [Depth Anything V2 - Relative](#node-31) | `DepthAnythingV2Preprocessor` | 1 / 2 | `IMAGE` |
| [DSINE Normal Map](#node-32) | `DSINE-NormalMapPreprocessor` | 1 / 3 | `IMAGE` |
| [LeReS Depth Map (enable boost for leres++)](#node-33) | `LeReS-DepthMapPreprocessor` | 1 / 4 | `IMAGE` |
| [MeshGraphormer Hand Refiner](#node-34) | `MeshGraphormer-DepthMapPreprocessor` | 1 / 7 | `IMAGE` · `MASK` |
| [MeshGraphormer Hand Refiner With External Detector](#node-35) | `MeshGraphormer+ImpactDetector-DepthMapPreprocessor` | 2 / 9 | `IMAGE` · `MASK` |
| [Metric3D Depth Map](#node-36) | `Metric3D-DepthMapPreprocessor` | 1 / 4 | `IMAGE` |
| [Metric3D Normal Map](#node-37) | `Metric3D-NormalMapPreprocessor` | 1 / 4 | `IMAGE` |
| [MiDaS Depth Map](#node-38) | `MiDaS-DepthMapPreprocessor` | 1 / 3 | `IMAGE` |
| [MiDaS Normal Map](#node-39) | `MiDaS-NormalMapPreprocessor` | 1 / 3 | `IMAGE` |
| [Zoe Depth Anything](#node-40) | `Zoe_DepthAnythingPreprocessor` | 1 / 2 | `IMAGE` |

<a name="node-31"></a>

### Depth Anything V2 - Relative

工作流标识 `DepthAnythingV2Preprocessor`　·　菜单 `ControlNet Preprocessors/Normal and Depth Estimators`

```mermaid
flowchart LR
    N["Depth Anything V2 - Relative"]
    A["image · IMAGE"] -->|必填| N
    B["ckpt_name · COMBO<br/>resolution · INT"] -->|可选| N
    N -->|输出| Z["IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 可选 | `ckpt_name` | `COMBO` | 下拉选项 |
| 可选 | `resolution` | `INT` | 64 ～ 16384 |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |

<a name="node-32"></a>

### DSINE Normal Map

工作流标识 `DSINE-NormalMapPreprocessor`　·　菜单 `ControlNet Preprocessors/Normal and Depth Estimators`

```mermaid
flowchart LR
    N["DSINE Normal Map"]
    A["image · IMAGE"] -->|必填| N
    B["fov · FLOAT<br/>iterations · INT<br/>resolution · INT"] -->|可选| N
    N -->|输出| Z["IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 可选 | `fov` | `FLOAT` | 0 ～ 365.0 |
| 可选 | `iterations` | `INT` | 1 ～ 20 |
| 可选 | `resolution` | `INT` | 64 ～ 16384 |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |

<a name="node-33"></a>

### LeReS Depth Map (enable boost for leres++)

工作流标识 `LeReS-DepthMapPreprocessor`　·　菜单 `ControlNet Preprocessors/Normal and Depth Estimators`

```mermaid
flowchart LR
    N["LeReS Depth Map (enable boost for leres++)"]
    A["image · IMAGE"] -->|必填| N
    B["rm_nearest · FLOAT<br/>rm_background · FLOAT<br/>boost · COMBO<br/>resolution · INT"] -->|可选| N
    N -->|输出| Z["IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 可选 | `rm_nearest` | `FLOAT` | 0 ～ 100.0 |
| 可选 | `rm_background` | `FLOAT` | 0 ～ 100.0 |
| 可选 | `boost` | `COMBO` | 下拉选项 |
| 可选 | `resolution` | `INT` | 64 ～ 16384 |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |

<a name="node-34"></a>

### MeshGraphormer Hand Refiner

工作流标识 `MeshGraphormer-DepthMapPreprocessor`　·　菜单 `ControlNet Preprocessors/Normal and Depth Estimators`

```mermaid
flowchart LR
    N["MeshGraphormer Hand Refiner"]
    A["image · IMAGE"] -->|必填| N
    B["mask_bbox_padding · INT<br/>resolution · INT<br/>mask_type · COMBO<br/>mask_expand · INT<br/>另有 3 项"] -->|可选| N
    N -->|输出| Z["IMAGE<br/>INPAINTING_MASK · MASK"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 可选 | `mask_bbox_padding` | `INT` | 0 ～ 100 |
| 可选 | `resolution` | `INT` | 64 ～ 16384 |
| 可选 | `mask_type` | `COMBO` | 下拉选项 |
| 可选 | `mask_expand` | `INT` | -16384 ～ 16384 |
| 可选 | `rand_seed` | `INT` | 整数 |
| 可选 | `detect_thr` | `FLOAT` | 0.1 ～ 1 |
| 可选 | `presence_thr` | `FLOAT` | 0.1 ～ 1 |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |
| 输出 2 | `INPAINTING_MASK` | `MASK` | 遮罩 |

<a name="node-35"></a>

### MeshGraphormer Hand Refiner With External Detector

工作流标识 `MeshGraphormer+ImpactDetector-DepthMapPreprocessor`　·　菜单 `ControlNet Preprocessors/Normal and Depth Estimators`

```mermaid
flowchart LR
    N["MeshGraphormer Hand Refiner With External Detector"]
    A["image · IMAGE<br/>bbox_detector · BBOX_DETECTOR"] -->|必填| N
    B["bbox_threshold · FLOAT<br/>bbox_dilation · INT<br/>bbox_crop_factor · FLOAT<br/>drop_size · INT<br/>另有 5 项"] -->|可选| N
    N -->|输出| Z["IMAGE<br/>INPAINTING_MASK · MASK"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `bbox_detector` | `BBOX_DETECTOR` | — |
| 可选 | `bbox_threshold` | `FLOAT` | 0.1 ～ 1 |
| 可选 | `bbox_dilation` | `INT` | -512 ～ 512 |
| 可选 | `bbox_crop_factor` | `FLOAT` | 1.0 ～ 10.0 |
| 可选 | `drop_size` | `INT` | 1 ～ 16384 |
| 可选 | `mask_bbox_padding` | `INT` | 0 ～ 100 |
| 可选 | `mask_type` | `COMBO` | 下拉选项 |
| 可选 | `mask_expand` | `INT` | -16384 ～ 16384 |
| 可选 | `rand_seed` | `INT` | 整数 |
| 可选 | `resolution` | `INT` | 64 ～ 16384 |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |
| 输出 2 | `INPAINTING_MASK` | `MASK` | 遮罩 |

<a name="node-36"></a>

### Metric3D Depth Map

工作流标识 `Metric3D-DepthMapPreprocessor`　·　菜单 `ControlNet Preprocessors/Normal and Depth Estimators`

```mermaid
flowchart LR
    N["Metric3D Depth Map"]
    A["image · IMAGE"] -->|必填| N
    B["backbone · COMBO<br/>fx · INT<br/>fy · INT<br/>resolution · INT"] -->|可选| N
    N -->|输出| Z["IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 可选 | `backbone` | `COMBO` | 下拉选项 |
| 可选 | `fx` | `INT` | 1 ～ 16384 |
| 可选 | `fy` | `INT` | 1 ～ 16384 |
| 可选 | `resolution` | `INT` | 64 ～ 16384 |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |

<a name="node-37"></a>

### Metric3D Normal Map

工作流标识 `Metric3D-NormalMapPreprocessor`　·　菜单 `ControlNet Preprocessors/Normal and Depth Estimators`

```mermaid
flowchart LR
    N["Metric3D Normal Map"]
    A["image · IMAGE"] -->|必填| N
    B["backbone · COMBO<br/>fx · INT<br/>fy · INT<br/>resolution · INT"] -->|可选| N
    N -->|输出| Z["IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 可选 | `backbone` | `COMBO` | 下拉选项 |
| 可选 | `fx` | `INT` | 1 ～ 16384 |
| 可选 | `fy` | `INT` | 1 ～ 16384 |
| 可选 | `resolution` | `INT` | 64 ～ 16384 |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |

<a name="node-38"></a>

### MiDaS Depth Map

工作流标识 `MiDaS-DepthMapPreprocessor`　·　菜单 `ControlNet Preprocessors/Normal and Depth Estimators`

```mermaid
flowchart LR
    N["MiDaS Depth Map"]
    A["image · IMAGE"] -->|必填| N
    B["a · FLOAT<br/>bg_threshold · FLOAT<br/>resolution · INT"] -->|可选| N
    N -->|输出| Z["IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 可选 | `a` | `FLOAT` | 0.0 ～ 15.707963267948966 |
| 可选 | `bg_threshold` | `FLOAT` | 0 ～ 1 |
| 可选 | `resolution` | `INT` | 64 ～ 16384 |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |

<a name="node-39"></a>

### MiDaS Normal Map

工作流标识 `MiDaS-NormalMapPreprocessor`　·　菜单 `ControlNet Preprocessors/Normal and Depth Estimators`

```mermaid
flowchart LR
    N["MiDaS Normal Map"]
    A["image · IMAGE"] -->|必填| N
    B["a · FLOAT<br/>bg_threshold · FLOAT<br/>resolution · INT"] -->|可选| N
    N -->|输出| Z["IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 可选 | `a` | `FLOAT` | 0.0 ～ 15.707963267948966 |
| 可选 | `bg_threshold` | `FLOAT` | 0 ～ 1 |
| 可选 | `resolution` | `INT` | 64 ～ 16384 |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |

<a name="node-40"></a>

### Zoe Depth Anything

工作流标识 `Zoe_DepthAnythingPreprocessor`　·　菜单 `ControlNet Preprocessors/Normal and Depth Estimators`

```mermaid
flowchart LR
    N["Zoe Depth Anything"]
    A["image · IMAGE"] -->|必填| N
    B["environment · COMBO<br/>resolution · INT"] -->|可选| N
    N -->|输出| Z["IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 可选 | `environment` | `COMBO` | 下拉选项 |
| 可选 | `resolution` | `INT` | 64 ～ 16384 |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |

[返回节点索引](../README.md#catalog)　·　[上一页](ports-03.md)　·　[下一页](ports-05.md)
