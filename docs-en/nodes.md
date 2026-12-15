# ControlNet Aux · Node index

[Back to README](../README.en.md) · [简体中文](../docs-cn/nodes.md)

Nodes are grouped by ComfyUI menu. Select a node for its wiring diagram, parameters and outputs. Use the exact `class_type` in API workflows.

Solid lines indicate required inputs and outputs. Dashed lines indicate optional inputs. Diagrams show up to four ports per group. The tables list every port in order.

<details>
<summary>Jump to a menu</summary>

- [ControlNet Preprocessors](#group-1) (8)
- [ControlNet Preprocessors/Faces and Poses Estimators](#group-2) (3)
- [ControlNet Preprocessors/Line Extractors](#group-3) (17)
- [ControlNet Preprocessors/Normal and Depth Estimators](#group-4) (13)
- [ControlNet Preprocessors/Optical Flow](#group-5) (2)
- [ControlNet Preprocessors/Recolor](#group-6) (2)
- [ControlNet Preprocessors/Semantic Segmentation](#group-7) (5)
- [ControlNet Preprocessors/T2IAdapter-only](#group-8) (2)
- [ControlNet Preprocessors/others](#group-9) (2)
- [ControlNet Preprocessors/tile](#group-10) (3)

</details>

<a name="group-1"></a>

### ControlNet Preprocessors

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [AIO Aux Preprocessor](ports-01.md#node-1) | `AIO_Preprocessor` | 1 / 2 | `IMAGE` |
| [ControlNetAuxSimpleAddText](ports-01.md#node-2) | `ControlNetAuxSimpleAddText` | 2 / 0 | `IMAGE` |
| [Enchance And Resize Hint Images](ports-01.md#node-3) | `HintImageEnchance` | 4 / 0 | `IMAGE` |
| [Execute All ControlNet Preprocessors](ports-01.md#node-4) | `ExecuteAllControlNetPreprocessors` | 1 / 1 | `IMAGE` |
| [Generation Resolution From Image](ports-01.md#node-5) | `ImageGenResolutionFromImage` | 1 / 0 | `INT` |
| [Generation Resolution From Latent](ports-01.md#node-6) | `ImageGenResolutionFromLatent` | 1 / 0 | `INT` |
| [Pixel Perfect Resolution](ports-01.md#node-7) | `PixelPerfectResolution` | 4 / 0 | `INT` |
| [Preprocessor Selector](ports-01.md#node-8) | `ControlNetPreprocessorSelector` | 1 / 0 | `COMBO` |

<a name="group-2"></a>

### ControlNet Preprocessors/Faces and Poses Estimators

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [DensePose Estimator](ports-01.md#node-9) | `DensePosePreprocessor` | 1 / 3 | `IMAGE` |
| [MediaPipe Face Mesh](ports-01.md#node-10) | `MediaPipe-FaceMeshPreprocessor` | 1 / 3 | `IMAGE` |
| [OpenPose Pose](ports-02.md#node-11) | `OpenposePreprocessor` | 1 / 5 | `IMAGE` · `POSE_KEYPOINT` |

<a name="group-3"></a>

### ControlNet Preprocessors/Line Extractors

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [Anime Lineart](ports-02.md#node-12) | `AnimeLineArtPreprocessor` | 1 / 1 | `IMAGE` |
| [AnyLine Lineart](ports-02.md#node-13) | `AnyLineArtPreprocessor_aux` | 1 / 6 | `IMAGE` |
| [Binary Lines](ports-02.md#node-14) | `BinaryPreprocessor` | 1 / 2 | `IMAGE` |
| [Canny Edge](ports-02.md#node-15) | `CannyEdgePreprocessor` | 1 / 3 | `IMAGE` |
| [Diffusion Edge (batch size ↑ =&gt; speed ↑, VRAM ↑)](ports-02.md#node-16) | `DiffusionEdge_Preprocessor` | 1 / 3 | `IMAGE` |
| [Fake Scribble Lines (aka scribble\_hed)](ports-02.md#node-17) | `FakeScribblePreprocessor` | 1 / 2 | `IMAGE` |
| [HED Soft-Edge Lines](ports-02.md#node-18) | `HEDPreprocessor` | 1 / 2 | `IMAGE` |
| [M-LSD Lines](ports-02.md#node-19) | `M-LSDPreprocessor` | 1 / 3 | `IMAGE` |
| [Manga Lineart (aka lineart\_anime\_denoise)](ports-02.md#node-20) | `Manga2Anime_LineArt_Preprocessor` | 1 / 1 | `IMAGE` |
| [PiDiNet Soft-Edge Lines](ports-03.md#node-21) | `PiDiNetPreprocessor` | 1 / 2 | `IMAGE` |
| [PyraCanny](ports-03.md#node-22) | `PyraCannyPreprocessor` | 1 / 3 | `IMAGE` |
| [Realistic Lineart](ports-03.md#node-23) | `LineArtPreprocessor` | 1 / 2 | `IMAGE` |
| [Scribble Lines](ports-03.md#node-24) | `ScribblePreprocessor` | 1 / 1 | `IMAGE` |
| [Scribble PiDiNet Lines](ports-03.md#node-25) | `Scribble_PiDiNet_Preprocessor` | 1 / 2 | `IMAGE` |
| [Scribble XDoG Lines](ports-03.md#node-26) | `Scribble_XDoG_Preprocessor` | 1 / 2 | `IMAGE` |
| [Standard Lineart](ports-03.md#node-27) | `LineartStandardPreprocessor` | 1 / 3 | `IMAGE` |
| [TEEDPreprocessor](ports-03.md#node-28) | `TEEDPreprocessor` | 1 / 2 | `IMAGE` |

<a name="group-4"></a>

### ControlNet Preprocessors/Normal and Depth Estimators

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [BAE Normal Map](ports-03.md#node-29) | `BAE-NormalMapPreprocessor` | 1 / 1 | `IMAGE` |
| [Depth Anything](ports-03.md#node-30) | `DepthAnythingPreprocessor` | 1 / 2 | `IMAGE` |
| [Depth Anything V2 - Relative](ports-04.md#node-31) | `DepthAnythingV2Preprocessor` | 1 / 2 | `IMAGE` |
| [DSINE Normal Map](ports-04.md#node-32) | `DSINE-NormalMapPreprocessor` | 1 / 3 | `IMAGE` |
| [LeReS Depth Map (enable boost for leres++)](ports-04.md#node-33) | `LeReS-DepthMapPreprocessor` | 1 / 4 | `IMAGE` |
| [MeshGraphormer Hand Refiner](ports-04.md#node-34) | `MeshGraphormer-DepthMapPreprocessor` | 1 / 7 | `IMAGE` · `MASK` |
| [MeshGraphormer Hand Refiner With External Detector](ports-04.md#node-35) | `MeshGraphormer+ImpactDetector-DepthMapPreprocessor` | 2 / 9 | `IMAGE` · `MASK` |
| [Metric3D Depth Map](ports-04.md#node-36) | `Metric3D-DepthMapPreprocessor` | 1 / 4 | `IMAGE` |
| [Metric3D Normal Map](ports-04.md#node-37) | `Metric3D-NormalMapPreprocessor` | 1 / 4 | `IMAGE` |
| [MiDaS Depth Map](ports-04.md#node-38) | `MiDaS-DepthMapPreprocessor` | 1 / 3 | `IMAGE` |
| [MiDaS Normal Map](ports-04.md#node-39) | `MiDaS-NormalMapPreprocessor` | 1 / 3 | `IMAGE` |
| [Zoe Depth Anything](ports-04.md#node-40) | `Zoe_DepthAnythingPreprocessor` | 1 / 2 | `IMAGE` |
| [Zoe Depth Map](ports-05.md#node-41) | `Zoe-DepthMapPreprocessor` | 1 / 1 | `IMAGE` |

<a name="group-5"></a>

### ControlNet Preprocessors/Optical Flow

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [Mask Optical Flow (DragNUWA)](ports-05.md#node-42) | `MaskOptFlow` | 2 / 0 | `OPTICAL_FLOW` · `IMAGE` |
| [Unimatch Optical Flow](ports-05.md#node-43) | `Unimatch_OptFlowPreprocessor` | 4 / 0 | `OPTICAL_FLOW` · `IMAGE` |

<a name="group-6"></a>

### ControlNet Preprocessors/Recolor

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [Image Intensity](ports-05.md#node-44) | `ImageIntensityDetector` | 1 / 2 | `IMAGE` |
| [Image Luminance](ports-05.md#node-45) | `ImageLuminanceDetector` | 1 / 2 | `IMAGE` |

<a name="group-7"></a>

### ControlNet Preprocessors/Semantic Segmentation

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [Anime Face Segmentor](ports-05.md#node-46) | `AnimeFace_SemSegPreprocessor` | 1 / 2 | `IMAGE` · `MASK` |
| [OneFormer ADE20K Segmentor](ports-05.md#node-47) | `OneFormer-ADE20K-SemSegPreprocessor` | 1 / 1 | `IMAGE` |
| [OneFormer COCO Segmentor](ports-05.md#node-48) | `OneFormer-COCO-SemSegPreprocessor` | 1 / 1 | `IMAGE` |
| [Semantic Segmentor (legacy, alias for UniFormer)](ports-05.md#node-49) | `SemSegPreprocessor` | 1 / 1 | `IMAGE` |
| [UniFormer Segmentor](ports-05.md#node-50) | `UniFormer-SemSegPreprocessor` | 1 / 1 | `IMAGE` |

<a name="group-8"></a>

### ControlNet Preprocessors/T2IAdapter-only

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [Color Pallete](ports-06.md#node-51) | `ColorPreprocessor` | 1 / 1 | `IMAGE` |
| [Content Shuffle](ports-06.md#node-52) | `ShufflePreprocessor` | 1 / 2 | `IMAGE` |

<a name="group-9"></a>

### ControlNet Preprocessors/others

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [Inpaint Preprocessor](ports-06.md#node-53) | `InpaintPreprocessor` | 2 / 1 | `IMAGE` |
| [SAM Segmentor](ports-06.md#node-54) | `SAMPreprocessor` | 1 / 1 | `IMAGE` |

<a name="group-10"></a>

### ControlNet Preprocessors/tile

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [Tile](ports-06.md#node-55) | `TilePreprocessor` | 1 / 2 | `IMAGE` |
| [TTPlanet Tile GuidedFilter](ports-06.md#node-56) | `TTPlanet_TileGF_Preprocessor` | 1 / 5 | `IMAGE` |
| [TTPlanet Tile Simple](ports-06.md#node-57) | `TTPlanet_TileSimple_Preprocessor` | 1 / 2 | `IMAGE` |
