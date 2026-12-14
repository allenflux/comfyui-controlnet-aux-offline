# ControlNet Aux · 接线图册

[返回节点索引](../README.md#catalog)　·　[上一页](ports-02.md)　·　[下一页](ports-04.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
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

工作流标识 `PiDiNetPreprocessor`　·　菜单 `ControlNet Preprocessors/Line Extractors`

![PiDiNet Soft-Edge Lines · 接线图](art/node-021.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 可选 | `safe` | `COMBO` | 下拉选项 |
| 可选 | `resolution` | `INT` | 64 ～ 16384 |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |

<a name="node-22"></a>

### PyraCanny

工作流标识 `PyraCannyPreprocessor`　·　菜单 `ControlNet Preprocessors/Line Extractors`

![PyraCanny · 接线图](art/node-022.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 可选 | `low_threshold` | `INT` | 0 ～ 255 |
| 可选 | `high_threshold` | `INT` | 0 ～ 255 |
| 可选 | `resolution` | `INT` | 64 ～ 16384 |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |

<a name="node-23"></a>

### Realistic Lineart

工作流标识 `LineArtPreprocessor`　·　菜单 `ControlNet Preprocessors/Line Extractors`

![Realistic Lineart · 接线图](art/node-023.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 可选 | `coarse` | `COMBO` | 下拉选项 |
| 可选 | `resolution` | `INT` | 64 ～ 16384 |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |

<a name="node-24"></a>

### Scribble Lines

工作流标识 `ScribblePreprocessor`　·　菜单 `ControlNet Preprocessors/Line Extractors`

![Scribble Lines · 接线图](art/node-024.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 可选 | `resolution` | `INT` | 64 ～ 16384 |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |

<a name="node-25"></a>

### Scribble PiDiNet Lines

工作流标识 `Scribble_PiDiNet_Preprocessor`　·　菜单 `ControlNet Preprocessors/Line Extractors`

![Scribble PiDiNet Lines · 接线图](art/node-025.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 可选 | `safe` | `COMBO` | 下拉选项 |
| 可选 | `resolution` | `INT` | 64 ～ 16384 |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |

<a name="node-26"></a>

### Scribble XDoG Lines

工作流标识 `Scribble_XDoG_Preprocessor`　·　菜单 `ControlNet Preprocessors/Line Extractors`

![Scribble XDoG Lines · 接线图](art/node-026.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 可选 | `threshold` | `INT` | 1 ～ 64 |
| 可选 | `resolution` | `INT` | 64 ～ 16384 |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |

<a name="node-27"></a>

### Standard Lineart

工作流标识 `LineartStandardPreprocessor`　·　菜单 `ControlNet Preprocessors/Line Extractors`

![Standard Lineart · 接线图](art/node-027.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 可选 | `guassian_sigma` | `FLOAT` | 0 ～ 100.0 |
| 可选 | `intensity_threshold` | `INT` | 0 ～ 16 |
| 可选 | `resolution` | `INT` | 64 ～ 16384 |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |

<a name="node-28"></a>

### TEEDPreprocessor

工作流标识 `TEEDPreprocessor`　·　菜单 `ControlNet Preprocessors/Line Extractors`

![TEEDPreprocessor · 接线图](art/node-028.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 可选 | `safe_steps` | `INT` | 0 ～ 10 |
| 可选 | `resolution` | `INT` | 64 ～ 16384 |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |

<a name="node-29"></a>

### BAE Normal Map

工作流标识 `BAE-NormalMapPreprocessor`　·　菜单 `ControlNet Preprocessors/Normal and Depth Estimators`

![BAE Normal Map · 接线图](art/node-029.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 可选 | `resolution` | `INT` | 64 ～ 16384 |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |

<a name="node-30"></a>

### Depth Anything

工作流标识 `DepthAnythingPreprocessor`　·　菜单 `ControlNet Preprocessors/Normal and Depth Estimators`

![Depth Anything · 接线图](art/node-030.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 可选 | `ckpt_name` | `COMBO` | 下拉选项 |
| 可选 | `resolution` | `INT` | 64 ～ 16384 |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |

[返回节点索引](../README.md#catalog)　·　[上一页](ports-02.md)　·　[下一页](ports-04.md)
