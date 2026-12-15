# ControlNet Aux · Node reference

[Node index](nodes.md) · [Previous](ports-02.md) · [Next](ports-04.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [PiDiNet Soft-Edge Lines](#node-21) | `PiDiNetPreprocessor` | 1 / 2 | `IMAGE` |
| [PyraCanny](#node-22) | `PyraCannyPreprocessor` | 1 / 3 | `IMAGE` |
| [Realistic Lineart](#node-23) | `LineArtPreprocessor` | 1 / 2 | `IMAGE` |
| [Scribble Lines](#node-24) | `ScribblePreprocessor` | 1 / 1 | `IMAGE` |
| [Scribble PiDiNet Lines](#node-25) | `Scribble_PiDiNet_Preprocessor` | 1 / 2 | `IMAGE` |
| [Scribble XDoG Lines](#node-26) | `Scribble_XDoG_Preprocessor` | 1 / 2 | `IMAGE` |
| [Standard Lineart](#node-27) | `LineartStandardPreprocessor` | 1 / 3 | `IMAGE` |
| [TEEDPreprocessor](#node-28) | `TEEDPreprocessor` | 1 / 2 | `IMAGE` |
| [BAE Normal Map](#node-29) | `BAE-NormalMapPreprocessor` | 1 / 1 | `IMAGE` |
| [Depth Anything](#node-30) | `DepthAnythingPreprocessor` | 1 / 2 | `IMAGE` |

<a name="node-21"></a>

### PiDiNet Soft-Edge Lines

Workflow ID `PiDiNetPreprocessor` · Menu `ControlNet Preprocessors/Line Extractors`

![PiDiNet Soft-Edge Lines · wiring diagram](../docs-cn/art/node-021.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Optional | `safe` | `COMBO` | Dropdown |
| Optional | `resolution` | `INT` | 64 to 16384 |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |

<a name="node-22"></a>

### PyraCanny

Workflow ID `PyraCannyPreprocessor` · Menu `ControlNet Preprocessors/Line Extractors`

![PyraCanny · wiring diagram](../docs-cn/art/node-022.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Optional | `low_threshold` | `INT` | 0 to 255 |
| Optional | `high_threshold` | `INT` | 0 to 255 |
| Optional | `resolution` | `INT` | 64 to 16384 |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |

<a name="node-23"></a>

### Realistic Lineart

Workflow ID `LineArtPreprocessor` · Menu `ControlNet Preprocessors/Line Extractors`

![Realistic Lineart · wiring diagram](../docs-cn/art/node-023.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Optional | `coarse` | `COMBO` | Dropdown |
| Optional | `resolution` | `INT` | 64 to 16384 |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |

<a name="node-24"></a>

### Scribble Lines

Workflow ID `ScribblePreprocessor` · Menu `ControlNet Preprocessors/Line Extractors`

![Scribble Lines · wiring diagram](../docs-cn/art/node-024.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Optional | `resolution` | `INT` | 64 to 16384 |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |

<a name="node-25"></a>

### Scribble PiDiNet Lines

Workflow ID `Scribble_PiDiNet_Preprocessor` · Menu `ControlNet Preprocessors/Line Extractors`

![Scribble PiDiNet Lines · wiring diagram](../docs-cn/art/node-025.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Optional | `safe` | `COMBO` | Dropdown |
| Optional | `resolution` | `INT` | 64 to 16384 |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |

<a name="node-26"></a>

### Scribble XDoG Lines

Workflow ID `Scribble_XDoG_Preprocessor` · Menu `ControlNet Preprocessors/Line Extractors`

![Scribble XDoG Lines · wiring diagram](../docs-cn/art/node-026.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Optional | `threshold` | `INT` | 1 to 64 |
| Optional | `resolution` | `INT` | 64 to 16384 |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |

<a name="node-27"></a>

### Standard Lineart

Workflow ID `LineartStandardPreprocessor` · Menu `ControlNet Preprocessors/Line Extractors`

![Standard Lineart · wiring diagram](../docs-cn/art/node-027.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Optional | `guassian_sigma` | `FLOAT` | 0 to 100.0 |
| Optional | `intensity_threshold` | `INT` | 0 to 16 |
| Optional | `resolution` | `INT` | 64 to 16384 |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |

<a name="node-28"></a>

### TEEDPreprocessor

Workflow ID `TEEDPreprocessor` · Menu `ControlNet Preprocessors/Line Extractors`

![TEEDPreprocessor · wiring diagram](../docs-cn/art/node-028.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Optional | `safe_steps` | `INT` | 0 to 10 |
| Optional | `resolution` | `INT` | 64 to 16384 |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |

<a name="node-29"></a>

### BAE Normal Map

Workflow ID `BAE-NormalMapPreprocessor` · Menu `ControlNet Preprocessors/Normal and Depth Estimators`

![BAE Normal Map · wiring diagram](../docs-cn/art/node-029.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Optional | `resolution` | `INT` | 64 to 16384 |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |

<a name="node-30"></a>

### Depth Anything

Workflow ID `DepthAnythingPreprocessor` · Menu `ControlNet Preprocessors/Normal and Depth Estimators`

![Depth Anything · wiring diagram](../docs-cn/art/node-030.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Optional | `ckpt_name` | `COMBO` | Dropdown |
| Optional | `resolution` | `INT` | 64 to 16384 |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |

[Node index](nodes.md) · [Previous](ports-02.md) · [Next](ports-04.md)
