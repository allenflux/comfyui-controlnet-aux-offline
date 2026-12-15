# ControlNet Aux · Node reference

[Node index](nodes.md) · [Previous](ports-05.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [Color Pallete](#node-51) | `ColorPreprocessor` | 1 / 1 | `IMAGE` |
| [Content Shuffle](#node-52) | `ShufflePreprocessor` | 1 / 2 | `IMAGE` |
| [Inpaint Preprocessor](#node-53) | `InpaintPreprocessor` | 2 / 1 | `IMAGE` |
| [SAM Segmentor](#node-54) | `SAMPreprocessor` | 1 / 1 | `IMAGE` |
| [Tile](#node-55) | `TilePreprocessor` | 1 / 2 | `IMAGE` |
| [TTPlanet Tile GuidedFilter](#node-56) | `TTPlanet_TileGF_Preprocessor` | 1 / 5 | `IMAGE` |
| [TTPlanet Tile Simple](#node-57) | `TTPlanet_TileSimple_Preprocessor` | 1 / 2 | `IMAGE` |

<a name="node-51"></a>

### Color Pallete

Workflow ID `ColorPreprocessor` · Menu `ControlNet Preprocessors/T2IAdapter-only`

![Color Pallete · wiring diagram](../docs-cn/art/node-051.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Optional | `resolution` | `INT` | 64 to 16384 |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |

<a name="node-52"></a>

### Content Shuffle

Workflow ID `ShufflePreprocessor` · Menu `ControlNet Preprocessors/T2IAdapter-only`

![Content Shuffle · wiring diagram](../docs-cn/art/node-052.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Optional | `resolution` | `INT` | 64 to 16384 |
| Optional | `seed` | `INT` | Integer |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |

<a name="node-53"></a>

### Inpaint Preprocessor

Workflow ID `InpaintPreprocessor` · Menu `ControlNet Preprocessors/others`

![Inpaint Preprocessor · wiring diagram](../docs-cn/art/node-053.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Required | `mask` | `MASK` | Mask |
| Optional | `black_pixel_for_xinsir_cn` | `BOOLEAN` | Boolean |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |

<a name="node-54"></a>

### SAM Segmentor

Workflow ID `SAMPreprocessor` · Menu `ControlNet Preprocessors/others`

![SAM Segmentor · wiring diagram](../docs-cn/art/node-054.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Optional | `resolution` | `INT` | 64 to 16384 |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |

<a name="node-55"></a>

### Tile

Workflow ID `TilePreprocessor` · Menu `ControlNet Preprocessors/tile`

![Tile · wiring diagram](../docs-cn/art/node-055.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Optional | `pyrUp_iters` | `INT` | 1 to 10 |
| Optional | `resolution` | `INT` | 64 to 16384 |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |

<a name="node-56"></a>

### TTPlanet Tile GuidedFilter

Workflow ID `TTPlanet_TileGF_Preprocessor` · Menu `ControlNet Preprocessors/tile`

![TTPlanet Tile GuidedFilter · wiring diagram](../docs-cn/art/node-056.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Optional | `scale_factor` | `FLOAT` | 1.0 to 8.0 |
| Optional | `blur_strength` | `FLOAT` | 1.0 to 10.0 |
| Optional | `radius` | `INT` | 1 to 20 |
| Optional | `eps` | `FLOAT` | 0.001 to 0.1 |
| Optional | `resolution` | `INT` | 64 to 16384 |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |

<a name="node-57"></a>

### TTPlanet Tile Simple

Workflow ID `TTPlanet_TileSimple_Preprocessor` · Menu `ControlNet Preprocessors/tile`

![TTPlanet Tile Simple · wiring diagram](../docs-cn/art/node-057.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Optional | `scale_factor` | `FLOAT` | 1.0 to 8.0 |
| Optional | `blur_strength` | `FLOAT` | 1.0 to 10.0 |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |

[Node index](nodes.md) · [Previous](ports-05.md)
