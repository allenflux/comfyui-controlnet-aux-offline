# ControlNet Aux · Node reference

[Node index](nodes.md) · [Previous](ports-03.md) · [Next](ports-05.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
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

Workflow ID `DepthAnythingV2Preprocessor` · Menu `ControlNet Preprocessors/Normal and Depth Estimators`

![Depth Anything V2 - Relative · wiring diagram](../docs-cn/art/node-031.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Optional | `ckpt_name` | `COMBO` | Dropdown |
| Optional | `resolution` | `INT` | 64 to 16384 |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |

<a name="node-32"></a>

### DSINE Normal Map

Workflow ID `DSINE-NormalMapPreprocessor` · Menu `ControlNet Preprocessors/Normal and Depth Estimators`

![DSINE Normal Map · wiring diagram](../docs-cn/art/node-032.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Optional | `fov` | `FLOAT` | 0 to 365.0 |
| Optional | `iterations` | `INT` | 1 to 20 |
| Optional | `resolution` | `INT` | 64 to 16384 |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |

<a name="node-33"></a>

### LeReS Depth Map (enable boost for leres++)

Workflow ID `LeReS-DepthMapPreprocessor` · Menu `ControlNet Preprocessors/Normal and Depth Estimators`

![LeReS Depth Map (enable boost for leres++) · wiring diagram](../docs-cn/art/node-033.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Optional | `rm_nearest` | `FLOAT` | 0 to 100.0 |
| Optional | `rm_background` | `FLOAT` | 0 to 100.0 |
| Optional | `boost` | `COMBO` | Dropdown |
| Optional | `resolution` | `INT` | 64 to 16384 |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |

<a name="node-34"></a>

### MeshGraphormer Hand Refiner

Workflow ID `MeshGraphormer-DepthMapPreprocessor` · Menu `ControlNet Preprocessors/Normal and Depth Estimators`

![MeshGraphormer Hand Refiner · wiring diagram](../docs-cn/art/node-034.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Optional | `mask_bbox_padding` | `INT` | 0 to 100 |
| Optional | `resolution` | `INT` | 64 to 16384 |
| Optional | `mask_type` | `COMBO` | Dropdown |
| Optional | `mask_expand` | `INT` | -16384 to 16384 |
| Optional | `rand_seed` | `INT` | Integer |
| Optional | `detect_thr` | `FLOAT` | 0.1 to 1 |
| Optional | `presence_thr` | `FLOAT` | 0.1 to 1 |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |
| Output 2 | `INPAINTING_MASK` | `MASK` | Mask |

<a name="node-35"></a>

### MeshGraphormer Hand Refiner With External Detector

Workflow ID `MeshGraphormer+ImpactDetector-DepthMapPreprocessor` · Menu `ControlNet Preprocessors/Normal and Depth Estimators`

![MeshGraphormer Hand Refiner With External Detector · wiring diagram](../docs-cn/art/node-035.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Required | `bbox_detector` | `BBOX_DETECTOR` | — |
| Optional | `bbox_threshold` | `FLOAT` | 0.1 to 1 |
| Optional | `bbox_dilation` | `INT` | -512 to 512 |
| Optional | `bbox_crop_factor` | `FLOAT` | 1.0 to 10.0 |
| Optional | `drop_size` | `INT` | 1 to 16384 |
| Optional | `mask_bbox_padding` | `INT` | 0 to 100 |
| Optional | `mask_type` | `COMBO` | Dropdown |
| Optional | `mask_expand` | `INT` | -16384 to 16384 |
| Optional | `rand_seed` | `INT` | Integer |
| Optional | `resolution` | `INT` | 64 to 16384 |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |
| Output 2 | `INPAINTING_MASK` | `MASK` | Mask |

<a name="node-36"></a>

### Metric3D Depth Map

Workflow ID `Metric3D-DepthMapPreprocessor` · Menu `ControlNet Preprocessors/Normal and Depth Estimators`

![Metric3D Depth Map · wiring diagram](../docs-cn/art/node-036.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Optional | `backbone` | `COMBO` | Dropdown |
| Optional | `fx` | `INT` | 1 to 16384 |
| Optional | `fy` | `INT` | 1 to 16384 |
| Optional | `resolution` | `INT` | 64 to 16384 |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |

<a name="node-37"></a>

### Metric3D Normal Map

Workflow ID `Metric3D-NormalMapPreprocessor` · Menu `ControlNet Preprocessors/Normal and Depth Estimators`

![Metric3D Normal Map · wiring diagram](../docs-cn/art/node-037.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Optional | `backbone` | `COMBO` | Dropdown |
| Optional | `fx` | `INT` | 1 to 16384 |
| Optional | `fy` | `INT` | 1 to 16384 |
| Optional | `resolution` | `INT` | 64 to 16384 |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |

<a name="node-38"></a>

### MiDaS Depth Map

Workflow ID `MiDaS-DepthMapPreprocessor` · Menu `ControlNet Preprocessors/Normal and Depth Estimators`

![MiDaS Depth Map · wiring diagram](../docs-cn/art/node-038.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Optional | `a` | `FLOAT` | 0.0 to 15.707963267948966 |
| Optional | `bg_threshold` | `FLOAT` | 0 to 1 |
| Optional | `resolution` | `INT` | 64 to 16384 |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |

<a name="node-39"></a>

### MiDaS Normal Map

Workflow ID `MiDaS-NormalMapPreprocessor` · Menu `ControlNet Preprocessors/Normal and Depth Estimators`

![MiDaS Normal Map · wiring diagram](../docs-cn/art/node-039.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Optional | `a` | `FLOAT` | 0.0 to 15.707963267948966 |
| Optional | `bg_threshold` | `FLOAT` | 0 to 1 |
| Optional | `resolution` | `INT` | 64 to 16384 |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |

<a name="node-40"></a>

### Zoe Depth Anything

Workflow ID `Zoe_DepthAnythingPreprocessor` · Menu `ControlNet Preprocessors/Normal and Depth Estimators`

![Zoe Depth Anything · wiring diagram](../docs-cn/art/node-040.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Optional | `environment` | `COMBO` | Dropdown |
| Optional | `resolution` | `INT` | 64 to 16384 |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |

[Node index](nodes.md) · [Previous](ports-03.md) · [Next](ports-05.md)
