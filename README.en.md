# Impact Pack

[简体中文](README.md) · English

## About

Detect objects, split an image into SEGS regions and refine each region with its own mask and conditioning.

**Features**

- Build `SEGS` regions from bounding boxes or segmentation masks
- Control denoising, feathering and refinement passes for each region
- Enable tiled encoding and decoding

<details>
<summary>Supported options for common parameters</summary>

- [Detailer (SEGS)](docs-en/ports-01.md#node-8) · `scheduler`  
  `simple` · `sgm_uniform` · `karras` · `exponential` · `ddim_uniform` · `beta` · `normal` · `linear_quadratic` · `kl_optimal` · `AYS SDXL` · `AYS SD1` · `AYS SVD` · `GITS[coeff=1.2]` · `LTXV[default]` · `OSS FLUX` · `OSS Wan` · `OSS Chroma`

</details>

<a name="catalog"></a>

[Browse all 197 nodes and wiring diagrams](docs-en/nodes.md)

## Examples

<details>
<summary>Refine detected objects by region</summary>

1. Detect objects in the image.
2. Split detections into regions.
3. Set inpainting conditions per region.
4. Composite the refined regions.

Nodes · [BBOX Detector (SEGS)](docs-en/ports-03.md#node-22) · [Detailer (SEGS)](docs-en/ports-01.md#node-8)

![Refine detected objects by region (Chinese diagram)](docs-cn/art/workflow.svg)

![BBOX Detector (SEGS) wiring diagram](docs-cn/art/node-022.svg)

</details>

<details>
<summary>Mask addition</summary>

The workflow adds uniform masks of `0.25` and `0.5` pixel by pixel and converts the sum to an image.

Example node · [Pixelwise(MASK + MASK)](docs-en/ports-07.md#node-69)

![Mask addition](docs-cn/art/node-069.svg)

</details>

## ComfyUI workflow

[Mask addition · API JSON](https://github.com/allenflux/comfyui-workflow-checks/blob/main/workflows/046-impact-add-masks.json)

The preview should measure `64 × 64` pixels.

<a name="install"></a>

## Installation

Install [ComfyUI](https://github.com/Comfy-Org/ComfyUI) and `comfy-cli`, then configure the CLI to use the registry that hosts this version.

```bash
comfy node install comfyui-impact-pack-offline@8.28.8 --mode local --no-deps --exit-on-fail
```

`--no-deps` skips dependency installation. The package uses the libraries in the image and the bundle. Restart ComfyUI, double-click the canvas and search for `Detailer (SEGS)`.

Reference environment · Linux x86_64 · Python 3.12 · ComfyUI 0.48.1

---

[Packaging](PACKAGING.md) · [License](LICENSE.txt) · [Original documentation](README.md#original)
