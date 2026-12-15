# ControlNet Aux · Node reference

[Node index](nodes.md) · [Next](ports-02.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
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

Workflow ID `AIO_Preprocessor` · Menu `ControlNet Preprocessors`

![AIO Aux Preprocessor · wiring diagram](../docs-cn/art/node-001.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Optional | `preprocessor` | `COMBO` | Dropdown |
| Optional | `resolution` | `INT` | 64 to 16384 |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |

<a name="node-2"></a>

### ControlNetAuxSimpleAddText

Workflow ID `ControlNetAuxSimpleAddText` · Menu `ControlNet Preprocessors`

![ControlNetAuxSimpleAddText · wiring diagram](../docs-cn/art/node-002.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Required | `text` | `STRING` | Text |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |

<a name="node-3"></a>

### Enchance And Resize Hint Images

Workflow ID `HintImageEnchance` · Menu `ControlNet Preprocessors`

![Enchance And Resize Hint Images · wiring diagram](../docs-cn/art/node-003.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `hint_image` | `IMAGE` | Image batch |
| Required | `image_gen_width` | `INT` | 64 to 8192 |
| Required | `image_gen_height` | `INT` | 64 to 8192 |
| Required | `resize_mode` | `COMBO` | Dropdown |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |

<a name="node-4"></a>

### Execute All ControlNet Preprocessors

Workflow ID `ExecuteAllControlNetPreprocessors` · Menu `ControlNet Preprocessors`

![Execute All ControlNet Preprocessors · wiring diagram](../docs-cn/art/node-004.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Optional | `resolution` | `INT` | 64 to 16384 |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |

<a name="node-5"></a>

### Generation Resolution From Image

Workflow ID `ImageGenResolutionFromImage` · Menu `ControlNet Preprocessors`

![Generation Resolution From Image · wiring diagram](../docs-cn/art/node-005.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Output 1 | `IMAGE_GEN_WIDTH (INT)` | `INT` | Integer |
| Output 2 | `IMAGE_GEN_HEIGHT (INT)` | `INT` | Integer |

<a name="node-6"></a>

### Generation Resolution From Latent

Workflow ID `ImageGenResolutionFromLatent` · Menu `ControlNet Preprocessors`

![Generation Resolution From Latent · wiring diagram](../docs-cn/art/node-006.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `latent` | `LATENT` | Latent samples |
| Output 1 | `IMAGE_GEN_WIDTH (INT)` | `INT` | Integer |
| Output 2 | `IMAGE_GEN_HEIGHT (INT)` | `INT` | Integer |

<a name="node-7"></a>

### Pixel Perfect Resolution

Workflow ID `PixelPerfectResolution` · Menu `ControlNet Preprocessors`

![Pixel Perfect Resolution · wiring diagram](../docs-cn/art/node-007.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `original_image` | `IMAGE` | Image batch |
| Required | `image_gen_width` | `INT` | 64 to 8192 |
| Required | `image_gen_height` | `INT` | 64 to 8192 |
| Required | `resize_mode` | `COMBO` | Dropdown |
| Output 1 | `RESOLUTION (INT)` | `INT` | Integer |

<a name="node-8"></a>

### Preprocessor Selector

Workflow ID `ControlNetPreprocessorSelector` · Menu `ControlNet Preprocessors`

![Preprocessor Selector · wiring diagram](../docs-cn/art/node-008.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `preprocessor` | `COMBO` | Dropdown |
| Output 1 | `preprocessor` | `COMBO` | Dropdown |

<a name="node-9"></a>

### DensePose Estimator

Workflow ID `DensePosePreprocessor` · Menu `ControlNet Preprocessors/Faces and Poses Estimators`

![DensePose Estimator · wiring diagram](../docs-cn/art/node-009.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Optional | `model` | `COMBO` | Dropdown |
| Optional | `cmap` | `COMBO` | Dropdown |
| Optional | `resolution` | `INT` | 64 to 16384 |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |

<a name="node-10"></a>

### MediaPipe Face Mesh

Workflow ID `MediaPipe-FaceMeshPreprocessor` · Menu `ControlNet Preprocessors/Faces and Poses Estimators`

![MediaPipe Face Mesh · wiring diagram](../docs-cn/art/node-010.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Optional | `max_faces` | `INT` | 1 to 50 |
| Optional | `min_confidence` | `FLOAT` | 0.1 to 1 |
| Optional | `resolution` | `INT` | 64 to 16384 |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |

[Node index](nodes.md) · [Next](ports-02.md)
