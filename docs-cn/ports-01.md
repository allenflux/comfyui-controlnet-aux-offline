# ControlNet Aux · 接线图册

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

![AIO Aux Preprocessor · 接线图](art/node-001.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 可选 | `preprocessor` | `COMBO` | 下拉选项 |
| 可选 | `resolution` | `INT` | 64 ～ 16384 |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |

<a name="node-2"></a>

### ControlNetAuxSimpleAddText

工作流标识 `ControlNetAuxSimpleAddText`　·　菜单 `ControlNet Preprocessors`

![ControlNetAuxSimpleAddText · 接线图](art/node-002.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `text` | `STRING` | 文本 |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |

<a name="node-3"></a>

### Enchance And Resize Hint Images

工作流标识 `HintImageEnchance`　·　菜单 `ControlNet Preprocessors`

![Enchance And Resize Hint Images · 接线图](art/node-003.svg)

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

![Execute All ControlNet Preprocessors · 接线图](art/node-004.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 可选 | `resolution` | `INT` | 64 ～ 16384 |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |

<a name="node-5"></a>

### Generation Resolution From Image

工作流标识 `ImageGenResolutionFromImage`　·　菜单 `ControlNet Preprocessors`

![Generation Resolution From Image · 接线图](art/node-005.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 输出 1 | `IMAGE_GEN_WIDTH (INT)` | `INT` | 整数 |
| 输出 2 | `IMAGE_GEN_HEIGHT (INT)` | `INT` | 整数 |

<a name="node-6"></a>

### Generation Resolution From Latent

工作流标识 `ImageGenResolutionFromLatent`　·　菜单 `ControlNet Preprocessors`

![Generation Resolution From Latent · 接线图](art/node-006.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `latent` | `LATENT` | 潜空间样本 |
| 输出 1 | `IMAGE_GEN_WIDTH (INT)` | `INT` | 整数 |
| 输出 2 | `IMAGE_GEN_HEIGHT (INT)` | `INT` | 整数 |

<a name="node-7"></a>

### Pixel Perfect Resolution

工作流标识 `PixelPerfectResolution`　·　菜单 `ControlNet Preprocessors`

![Pixel Perfect Resolution · 接线图](art/node-007.svg)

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

![Preprocessor Selector · 接线图](art/node-008.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `preprocessor` | `COMBO` | 下拉选项 |
| 输出 1 | `preprocessor` | `COMBO` | 下拉选项 |

<a name="node-9"></a>

### DensePose Estimator

工作流标识 `DensePosePreprocessor`　·　菜单 `ControlNet Preprocessors/Faces and Poses Estimators`

![DensePose Estimator · 接线图](art/node-009.svg)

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

![MediaPipe Face Mesh · 接线图](art/node-010.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 可选 | `max_faces` | `INT` | 1 ～ 50 |
| 可选 | `min_confidence` | `FLOAT` | 0.1 ～ 1 |
| 可选 | `resolution` | `INT` | 64 ～ 16384 |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |

[返回节点索引](../README.md#catalog)　·　[下一页](ports-02.md)
