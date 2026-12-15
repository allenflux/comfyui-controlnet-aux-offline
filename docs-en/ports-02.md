# ControlNet Aux · Node reference

[Node index](nodes.md) · [Previous](ports-01.md) · [Next](ports-03.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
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

Workflow ID `OpenposePreprocessor` · Menu `ControlNet Preprocessors/Faces and Poses Estimators`

![OpenPose Pose · wiring diagram](../docs-cn/art/node-011.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Optional | `detect_hand` | `COMBO` | Dropdown |
| Optional | `detect_body` | `COMBO` | Dropdown |
| Optional | `detect_face` | `COMBO` | Dropdown |
| Optional | `resolution` | `INT` | 64 to 16384 |
| Optional | `scale_stick_for_xinsr_cn` | `COMBO` | Dropdown |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |
| Output 2 | `POSE_KEYPOINT` | `POSE_KEYPOINT` | — |

<a name="node-12"></a>

### Anime Lineart

Workflow ID `AnimeLineArtPreprocessor` · Menu `ControlNet Preprocessors/Line Extractors`

![Anime Lineart · wiring diagram](../docs-cn/art/node-012.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Optional | `resolution` | `INT` | 64 to 16384 |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |

<a name="node-13"></a>

### AnyLine Lineart

Workflow ID `AnyLineArtPreprocessor_aux` · Menu `ControlNet Preprocessors/Line Extractors`

![AnyLine Lineart · wiring diagram](../docs-cn/art/node-013.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Optional | `merge_with_lineart` | `COMBO` | Dropdown |
| Optional | `resolution` | `INT` | 64 to 16384 |
| Optional | `lineart_lower_bound` | `FLOAT` | 0 to 1 |
| Optional | `lineart_upper_bound` | `FLOAT` | 0 to 1 |
| Optional | `object_min_size` | `INT` | 1 to 16384 |
| Optional | `object_connectivity` | `INT` | 1 to 16384 |
| Output 1 | `image` | `IMAGE` | Image batch |

<a name="node-14"></a>

### Binary Lines

Workflow ID `BinaryPreprocessor` · Menu `ControlNet Preprocessors/Line Extractors`

![Binary Lines · wiring diagram](../docs-cn/art/node-014.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Optional | `bin_threshold` | `INT` | 0 to 255 |
| Optional | `resolution` | `INT` | 64 to 16384 |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |

<a name="node-15"></a>

### Canny Edge

Workflow ID `CannyEdgePreprocessor` · Menu `ControlNet Preprocessors/Line Extractors`

![Canny Edge · wiring diagram](../docs-cn/art/node-015.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Optional | `low_threshold` | `INT` | 0 to 255 |
| Optional | `high_threshold` | `INT` | 0 to 255 |
| Optional | `resolution` | `INT` | 64 to 16384 |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |

<a name="node-16"></a>

### Diffusion Edge (batch size ↑ =&gt; speed ↑, VRAM ↑)

Workflow ID `DiffusionEdge_Preprocessor` · Menu `ControlNet Preprocessors/Line Extractors`

![Diffusion Edge (batch size ↑ => speed ↑, VRAM ↑) · wiring diagram](../docs-cn/art/node-016.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Optional | `environment` | `COMBO` | Dropdown |
| Optional | `patch_batch_size` | `INT` | 1 to 16 |
| Optional | `resolution` | `INT` | 64 to 16384 |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |

<a name="node-17"></a>

### Fake Scribble Lines (aka scribble\_hed)

Workflow ID `FakeScribblePreprocessor` · Menu `ControlNet Preprocessors/Line Extractors`

![Fake Scribble Lines (aka scribble_hed) · wiring diagram](../docs-cn/art/node-017.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Optional | `safe` | `COMBO` | Dropdown |
| Optional | `resolution` | `INT` | 64 to 16384 |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |

<a name="node-18"></a>

### HED Soft-Edge Lines

Workflow ID `HEDPreprocessor` · Menu `ControlNet Preprocessors/Line Extractors`

![HED Soft-Edge Lines · wiring diagram](../docs-cn/art/node-018.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Optional | `safe` | `COMBO` | Dropdown |
| Optional | `resolution` | `INT` | 64 to 16384 |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |

<a name="node-19"></a>

### M-LSD Lines

Workflow ID `M-LSDPreprocessor` · Menu `ControlNet Preprocessors/Line Extractors`

![M-LSD Lines · wiring diagram](../docs-cn/art/node-019.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Optional | `score_threshold` | `FLOAT` | 0.01 to 2.0 |
| Optional | `dist_threshold` | `FLOAT` | 0.01 to 20.0 |
| Optional | `resolution` | `INT` | 64 to 16384 |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |

<a name="node-20"></a>

### Manga Lineart (aka lineart\_anime\_denoise)

Workflow ID `Manga2Anime_LineArt_Preprocessor` · Menu `ControlNet Preprocessors/Line Extractors`

![Manga Lineart (aka lineart_anime_denoise) · wiring diagram](../docs-cn/art/node-020.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Optional | `resolution` | `INT` | 64 to 16384 |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |

[Node index](nodes.md) · [Previous](ports-01.md) · [Next](ports-03.md)
