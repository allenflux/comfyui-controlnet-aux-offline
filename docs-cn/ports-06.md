# ControlNet Aux · 接线图册

[返回节点索引](../README.md#catalog)　·　[上一页](ports-05.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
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

工作流标识 `ColorPreprocessor`　·　菜单 `ControlNet Preprocessors/T2IAdapter-only`

![Color Pallete · 接线图](art/node-051.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 可选 | `resolution` | `INT` | 64 ～ 16384 |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |

<a name="node-52"></a>

### Content Shuffle

工作流标识 `ShufflePreprocessor`　·　菜单 `ControlNet Preprocessors/T2IAdapter-only`

![Content Shuffle · 接线图](art/node-052.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 可选 | `resolution` | `INT` | 64 ～ 16384 |
| 可选 | `seed` | `INT` | 整数 |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |

<a name="node-53"></a>

### Inpaint Preprocessor

工作流标识 `InpaintPreprocessor`　·　菜单 `ControlNet Preprocessors/others`

![Inpaint Preprocessor · 接线图](art/node-053.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `mask` | `MASK` | 遮罩 |
| 可选 | `black_pixel_for_xinsir_cn` | `BOOLEAN` | 布尔值 |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |

<a name="node-54"></a>

### SAM Segmentor

工作流标识 `SAMPreprocessor`　·　菜单 `ControlNet Preprocessors/others`

![SAM Segmentor · 接线图](art/node-054.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 可选 | `resolution` | `INT` | 64 ～ 16384 |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |

<a name="node-55"></a>

### Tile

工作流标识 `TilePreprocessor`　·　菜单 `ControlNet Preprocessors/tile`

![Tile · 接线图](art/node-055.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 可选 | `pyrUp_iters` | `INT` | 1 ～ 10 |
| 可选 | `resolution` | `INT` | 64 ～ 16384 |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |

<a name="node-56"></a>

### TTPlanet Tile GuidedFilter

工作流标识 `TTPlanet_TileGF_Preprocessor`　·　菜单 `ControlNet Preprocessors/tile`

![TTPlanet Tile GuidedFilter · 接线图](art/node-056.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 可选 | `scale_factor` | `FLOAT` | 1.0 ～ 8.0 |
| 可选 | `blur_strength` | `FLOAT` | 1.0 ～ 10.0 |
| 可选 | `radius` | `INT` | 1 ～ 20 |
| 可选 | `eps` | `FLOAT` | 0.001 ～ 0.1 |
| 可选 | `resolution` | `INT` | 64 ～ 16384 |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |

<a name="node-57"></a>

### TTPlanet Tile Simple

工作流标识 `TTPlanet_TileSimple_Preprocessor`　·　菜单 `ControlNet Preprocessors/tile`

![TTPlanet Tile Simple · 接线图](art/node-057.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 可选 | `scale_factor` | `FLOAT` | 1.0 ～ 8.0 |
| 可选 | `blur_strength` | `FLOAT` | 1.0 ～ 10.0 |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |

[返回节点索引](../README.md#catalog)　·　[上一页](ports-05.md)
