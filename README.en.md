# ControlNet Aux

[简体中文](README.md) · English

## About

Extract edges, line art, depth, normals or poses from a reference image to guide ControlNet generation.

**Features**

- Extract edges, line art, normals and depth maps
- Prepare pose and semantic segmentation maps
- Switch preprocessors and set resolution in one node

<a name="catalog"></a>

[Browse all 57 nodes and wiring diagrams](docs-en/nodes.md)

## Examples

<details>
<summary>Extract edges from a reference image</summary>

1. Load a reference photo.
2. Choose edge detection.
3. Adjust preprocessing resolution.
4. Send the edges to ControlNet.

Nodes · [AIO Aux Preprocessor](docs-en/ports-01.md#node-1)

![Extract edges from a reference image (Chinese diagram)](docs-cn/art/workflow.svg)

![AIO Aux Preprocessor wiring diagram](docs-cn/art/node-001.svg)

</details>

<details>
<summary>Set Canny edge thresholds</summary>

Canny edge detection runs on a solid image with a low threshold of `40` and a high threshold of `120`.

Example node · [Canny Edge](docs-en/ports-02.md#node-15)

![Set Canny edge thresholds](docs-cn/art/node-015.svg)

</details>

## ComfyUI workflow

[Set Canny edge thresholds · API JSON](https://github.com/allenflux/comfyui-workflow-checks/blob/main/workflows/164-aux-canny.json)

The preview should measure `64 × 64` pixels.

<a name="install"></a>

## Installation

Install [ComfyUI](https://github.com/Comfy-Org/ComfyUI) and `comfy-cli`, then configure the CLI to use the registry that hosts this version.

```bash
comfy node install comfyui-controlnet-aux-offline@1.2.0 --mode local --no-deps --exit-on-fail
```

`--no-deps` skips dependency installation. The package uses the libraries in the image and the bundle. Restart ComfyUI, double-click the canvas and search for `AIO Aux Preprocessor`.

Reference environment · Linux x86_64 · Python 3.12 · ComfyUI 0.48.1

---

[Packaging](PACKAGING.md) · [License](LICENSE.txt) · [Original documentation](README.md#original)
