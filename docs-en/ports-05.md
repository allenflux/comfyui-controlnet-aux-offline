# ControlNet Aux · Node reference

[Node index](nodes.md) · [Previous](ports-04.md) · [Next](ports-06.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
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

Workflow ID `Zoe-DepthMapPreprocessor` · Menu `ControlNet Preprocessors/Normal and Depth Estimators`

![Zoe Depth Map · wiring diagram](../docs-cn/art/node-041.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Optional | `resolution` | `INT` | 64 to 16384 |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |

<a name="node-42"></a>

### Mask Optical Flow (DragNUWA)

Workflow ID `MaskOptFlow` · Menu `ControlNet Preprocessors/Optical Flow`

![Mask Optical Flow (DragNUWA) · wiring diagram](../docs-cn/art/node-042.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `optical_flow` | `OPTICAL_FLOW` | — |
| Required | `mask` | `MASK` | Mask |
| Output 1 | `OPTICAL_FLOW` | `OPTICAL_FLOW` | — |
| Output 2 | `PREVIEW_IMAGE` | `IMAGE` | Image batch |

<a name="node-43"></a>

### Unimatch Optical Flow

Workflow ID `Unimatch_OptFlowPreprocessor` · Menu `ControlNet Preprocessors/Optical Flow`

![Unimatch Optical Flow · wiring diagram](../docs-cn/art/node-043.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Required | `ckpt_name` | `COMBO` | Dropdown |
| Required | `backward_flow` | `BOOLEAN` | Boolean |
| Required | `bidirectional_flow` | `BOOLEAN` | Boolean |
| Output 1 | `OPTICAL_FLOW` | `OPTICAL_FLOW` | — |
| Output 2 | `PREVIEW_IMAGE` | `IMAGE` | Image batch |

<a name="node-44"></a>

### Image Intensity

Workflow ID `ImageIntensityDetector` · Menu `ControlNet Preprocessors/Recolor`

![Image Intensity · wiring diagram](../docs-cn/art/node-044.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Optional | `gamma_correction` | `FLOAT` | 0.1 to 2.0 |
| Optional | `resolution` | `INT` | 64 to 16384 |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |

<a name="node-45"></a>

### Image Luminance

Workflow ID `ImageLuminanceDetector` · Menu `ControlNet Preprocessors/Recolor`

![Image Luminance · wiring diagram](../docs-cn/art/node-045.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Optional | `gamma_correction` | `FLOAT` | 0.1 to 2.0 |
| Optional | `resolution` | `INT` | 64 to 16384 |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |

<a name="node-46"></a>

### Anime Face Segmentor

Workflow ID `AnimeFace_SemSegPreprocessor` · Menu `ControlNet Preprocessors/Semantic Segmentation`

![Anime Face Segmentor · wiring diagram](../docs-cn/art/node-046.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Optional | `remove_background_using_abg` | `BOOLEAN` | Boolean |
| Optional | `resolution` | `INT` | 512 to 512 |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |
| Output 2 | `ABG_CHARACTER_MASK (MASK)` | `MASK` | Mask |

<a name="node-47"></a>

### OneFormer ADE20K Segmentor

Workflow ID `OneFormer-ADE20K-SemSegPreprocessor` · Menu `ControlNet Preprocessors/Semantic Segmentation`

![OneFormer ADE20K Segmentor · wiring diagram](../docs-cn/art/node-047.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Optional | `resolution` | `INT` | 64 to 16384 |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |

<a name="node-48"></a>

### OneFormer COCO Segmentor

Workflow ID `OneFormer-COCO-SemSegPreprocessor` · Menu `ControlNet Preprocessors/Semantic Segmentation`

![OneFormer COCO Segmentor · wiring diagram](../docs-cn/art/node-048.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Optional | `resolution` | `INT` | 64 to 16384 |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |

<a name="node-49"></a>

### Semantic Segmentor (legacy, alias for UniFormer)

Workflow ID `SemSegPreprocessor` · Menu `ControlNet Preprocessors/Semantic Segmentation`

![Semantic Segmentor (legacy, alias for UniFormer) · wiring diagram](../docs-cn/art/node-049.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Optional | `resolution` | `INT` | 64 to 16384 |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |

<a name="node-50"></a>

### UniFormer Segmentor

Workflow ID `UniFormer-SemSegPreprocessor` · Menu `ControlNet Preprocessors/Semantic Segmentation`

![UniFormer Segmentor · wiring diagram](../docs-cn/art/node-050.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Optional | `resolution` | `INT` | 64 to 16384 |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |

[Node index](nodes.md) · [Previous](ports-04.md) · [Next](ports-06.md)
