# comfyui\_controlnet\_aux · 接线图册

[返回节点索引](../README.md#catalog)　·　[上一页](ports-01.md)　·　[下一页](ports-03.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [OpenPose Pose](#node-11) | `OpenposePreprocessor` | 1 / 5 | `IMAGE` · `POSE_KEYPOINT` |
| [Anime Lineart](#node-12) | `AnimeLineArtPreprocessor` | 1 / 1 | `IMAGE` |
| [AnyLine Lineart](#node-13) | `AnyLineArtPreprocessor_aux` | 1 / 6 | `IMAGE` |
| [Binary Lines](#node-14) | `BinaryPreprocessor` | 1 / 2 | `IMAGE` |
| [Canny Edge](#node-15) | `CannyEdgePreprocessor` | 1 / 3 | `IMAGE` |
| [Diffusion Edge (batch size ↑ =&gt; speed ↑, VRAM ↑)](#node-16) | `DiffusionEdge_Preprocessor` | 1 / 3 | `IMAGE` |
| [Fake Scribble Lines (aka scribble\_hed)](#node-17) | `FakeScribblePreprocessor` | 1 / 2 | `IMAGE` |
| [HED Soft-Edge Lines](#node-18) | `HEDPreprocessor` | 1 / 2 | `IMAGE` |
| [M-LSD Lines](#node-19) | `M-LSDPreprocessor` | 1 / 3 | `IMAGE` |
| [Manga Lineart (aka lineart\_anime\_denoise)](#node-20) | `Manga2Anime_LineArt_Preprocessor` | 1 / 1 | `IMAGE` |

<a name="node-11"></a>

### OpenPose Pose

工作流标识 `OpenposePreprocessor`　·　菜单 `ControlNet Preprocessors/Faces and Poses Estimators`

```mermaid
flowchart LR
    N["OpenPose Pose"]
    A["image · IMAGE"] -->|必填| N
    B["detect_hand · COMBO<br/>detect_body · COMBO<br/>detect_face · COMBO<br/>resolution · INT<br/>另有 1 项"] -->|可选| N
    N -->|输出| Z["IMAGE<br/>POSE_KEYPOINT"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 可选 | `detect_hand` | `COMBO` | 下拉选项 |
| 可选 | `detect_body` | `COMBO` | 下拉选项 |
| 可选 | `detect_face` | `COMBO` | 下拉选项 |
| 可选 | `resolution` | `INT` | 64 ～ 16384 |
| 可选 | `scale_stick_for_xinsr_cn` | `COMBO` | 下拉选项 |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |
| 输出 2 | `POSE_KEYPOINT` | `POSE_KEYPOINT` | — |

<a name="node-12"></a>

### Anime Lineart

工作流标识 `AnimeLineArtPreprocessor`　·　菜单 `ControlNet Preprocessors/Line Extractors`

```mermaid
flowchart LR
    N["Anime Lineart"]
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

<a name="node-13"></a>

### AnyLine Lineart

工作流标识 `AnyLineArtPreprocessor_aux`　·　菜单 `ControlNet Preprocessors/Line Extractors`

```mermaid
flowchart LR
    N["AnyLine Lineart"]
    A["image · IMAGE"] -->|必填| N
    B["merge_with_lineart · COMBO<br/>resolution · INT<br/>lineart_lower_bound · FLOAT<br/>lineart_upper_bound · FLOAT<br/>另有 2 项"] -->|可选| N
    N -->|输出| Z["image · IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 可选 | `merge_with_lineart` | `COMBO` | 下拉选项 |
| 可选 | `resolution` | `INT` | 64 ～ 16384 |
| 可选 | `lineart_lower_bound` | `FLOAT` | 0 ～ 1 |
| 可选 | `lineart_upper_bound` | `FLOAT` | 0 ～ 1 |
| 可选 | `object_min_size` | `INT` | 1 ～ 16384 |
| 可选 | `object_connectivity` | `INT` | 1 ～ 16384 |
| 输出 1 | `image` | `IMAGE` | 图像批次 |

<a name="node-14"></a>

### Binary Lines

工作流标识 `BinaryPreprocessor`　·　菜单 `ControlNet Preprocessors/Line Extractors`

```mermaid
flowchart LR
    N["Binary Lines"]
    A["image · IMAGE"] -->|必填| N
    B["bin_threshold · INT<br/>resolution · INT"] -->|可选| N
    N -->|输出| Z["IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 可选 | `bin_threshold` | `INT` | 0 ～ 255 |
| 可选 | `resolution` | `INT` | 64 ～ 16384 |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |

<a name="node-15"></a>

### Canny Edge

工作流标识 `CannyEdgePreprocessor`　·　菜单 `ControlNet Preprocessors/Line Extractors`

```mermaid
flowchart LR
    N["Canny Edge"]
    A["image · IMAGE"] -->|必填| N
    B["low_threshold · INT<br/>high_threshold · INT<br/>resolution · INT"] -->|可选| N
    N -->|输出| Z["IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 可选 | `low_threshold` | `INT` | 0 ～ 255 |
| 可选 | `high_threshold` | `INT` | 0 ～ 255 |
| 可选 | `resolution` | `INT` | 64 ～ 16384 |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |

<a name="node-16"></a>

### Diffusion Edge (batch size ↑ =&gt; speed ↑, VRAM ↑)

工作流标识 `DiffusionEdge_Preprocessor`　·　菜单 `ControlNet Preprocessors/Line Extractors`

```mermaid
flowchart LR
    N["Diffusion Edge (batch size      speed    VRAM  )"]
    A["image · IMAGE"] -->|必填| N
    B["environment · COMBO<br/>patch_batch_size · INT<br/>resolution · INT"] -->|可选| N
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
| 可选 | `patch_batch_size` | `INT` | 1 ～ 16 |
| 可选 | `resolution` | `INT` | 64 ～ 16384 |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |

<a name="node-17"></a>

### Fake Scribble Lines (aka scribble\_hed)

工作流标识 `FakeScribblePreprocessor`　·　菜单 `ControlNet Preprocessors/Line Extractors`

```mermaid
flowchart LR
    N["Fake Scribble Lines (aka scribble_hed)"]
    A["image · IMAGE"] -->|必填| N
    B["safe · COMBO<br/>resolution · INT"] -->|可选| N
    N -->|输出| Z["IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 可选 | `safe` | `COMBO` | 下拉选项 |
| 可选 | `resolution` | `INT` | 64 ～ 16384 |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |

<a name="node-18"></a>

### HED Soft-Edge Lines

工作流标识 `HEDPreprocessor`　·　菜单 `ControlNet Preprocessors/Line Extractors`

```mermaid
flowchart LR
    N["HED Soft-Edge Lines"]
    A["image · IMAGE"] -->|必填| N
    B["safe · COMBO<br/>resolution · INT"] -->|可选| N
    N -->|输出| Z["IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 可选 | `safe` | `COMBO` | 下拉选项 |
| 可选 | `resolution` | `INT` | 64 ～ 16384 |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |

<a name="node-19"></a>

### M-LSD Lines

工作流标识 `M-LSDPreprocessor`　·　菜单 `ControlNet Preprocessors/Line Extractors`

```mermaid
flowchart LR
    N["M-LSD Lines"]
    A["image · IMAGE"] -->|必填| N
    B["score_threshold · FLOAT<br/>dist_threshold · FLOAT<br/>resolution · INT"] -->|可选| N
    N -->|输出| Z["IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 可选 | `score_threshold` | `FLOAT` | 0.01 ～ 2.0 |
| 可选 | `dist_threshold` | `FLOAT` | 0.01 ～ 20.0 |
| 可选 | `resolution` | `INT` | 64 ～ 16384 |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |

<a name="node-20"></a>

### Manga Lineart (aka lineart\_anime\_denoise)

工作流标识 `Manga2Anime_LineArt_Preprocessor`　·　菜单 `ControlNet Preprocessors/Line Extractors`

```mermaid
flowchart LR
    N["Manga Lineart (aka lineart_anime_denoise)"]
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

[返回节点索引](../README.md#catalog)　·　[上一页](ports-01.md)　·　[下一页](ports-03.md)
