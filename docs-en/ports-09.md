# Impact Pack · Node reference

[Node index](nodes.md) · [Previous](ports-08.md) · [Next](ports-10.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [Edit BasicPipe](#node-81) | `EditBasicPipe` | 1 / 5 | `BASIC_PIPE` |
| [Edit DetailerPipe](#node-82) | `EditDetailerPipe` | 4 / 9 | `DETAILER_PIPE` |
| [Edit DetailerPipe (SDXL)](#node-83) | `EditDetailerPipeSDXL` | 4 / 13 | `DETAILER_PIPE` |
| [FromBasicPipe](#node-84) | `FromBasicPipe` | 1 / 0 | `MODEL` · `CLIP` · `VAE` … |
| [FromBasicPipe\_v2](#node-85) | `FromBasicPipe_v2` | 1 / 0 | `BASIC_PIPE` · `MODEL` · `CLIP` … |
| [FromDetailer (SDXL/pipe)](#node-86) | `FromDetailerPipeSDXL` | 1 / 0 | `DETAILER_PIPE` · `MODEL` · `CLIP` … |
| [FromDetailerPipe](#node-87) | `FromDetailerPipe` | 1 / 0 | `MODEL` · `CLIP` · `VAE` … |
| [FromDetailerPipe\_v2](#node-88) | `FromDetailerPipe_v2` | 1 / 0 | `DETAILER_PIPE` · `MODEL` · `CLIP` … |
| [ToBasicPipe](#node-89) | `ToBasicPipe` | 5 / 0 | `BASIC_PIPE` |
| [ToDetailerPipe](#node-90) | `ToDetailerPipe` | 9 / 3 | `DETAILER_PIPE` |

<a name="node-81"></a>

### Edit BasicPipe

Workflow ID `EditBasicPipe` · Menu `ImpactPack/Pipe`

![Edit BasicPipe · wiring diagram](../docs-cn/art/node-081.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `basic_pipe` | `BASIC_PIPE` | — |
| Optional | `model` | `MODEL` | Diffusion model |
| Optional | `clip` | `CLIP` | Text encoder |
| Optional | `vae` | `VAE` | VAE |
| Optional | `positive` | `CONDITIONING` | Conditioning |
| Optional | `negative` | `CONDITIONING` | Conditioning |
| Output 1 | `basic_pipe` | `BASIC_PIPE` | — |

<a name="node-82"></a>

### Edit DetailerPipe

Workflow ID `EditDetailerPipe` · Menu `ImpactPack/Pipe`

![Edit DetailerPipe · wiring diagram](../docs-cn/art/node-082.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `detailer_pipe` | `DETAILER_PIPE` | — |
| Required | `wildcard` | `STRING` | Text |
| Required | `Select to add LoRA` | `COMBO` | Dropdown |
| Required | `Select to add Wildcard` | `COMBO` | Dropdown |
| Optional | `model` | `MODEL` | Diffusion model |
| Optional | `clip` | `CLIP` | Text encoder |
| Optional | `vae` | `VAE` | VAE |
| Optional | `positive` | `CONDITIONING` | Conditioning |
| Optional | `negative` | `CONDITIONING` | Conditioning |
| Optional | `bbox_detector` | `BBOX_DETECTOR` | — |
| Optional | `sam_model` | `SAM_MODEL` | — |
| Optional | `segm_detector` | `SEGM_DETECTOR` | — |
| Optional | `detailer_hook` | `DETAILER_HOOK` | — |
| Output 1 | `detailer_pipe` | `DETAILER_PIPE` | — |

<a name="node-83"></a>

### Edit DetailerPipe (SDXL)

Workflow ID `EditDetailerPipeSDXL` · Menu `ImpactPack/Pipe`

![Edit DetailerPipe (SDXL) · wiring diagram](../docs-cn/art/node-083.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `detailer_pipe` | `DETAILER_PIPE` | — |
| Required | `wildcard` | `STRING` | Text |
| Required | `Select to add LoRA` | `COMBO` | Dropdown |
| Required | `Select to add Wildcard` | `COMBO` | Dropdown |
| Optional | `model` | `MODEL` | Diffusion model |
| Optional | `clip` | `CLIP` | Text encoder |
| Optional | `vae` | `VAE` | VAE |
| Optional | `positive` | `CONDITIONING` | Conditioning |
| Optional | `negative` | `CONDITIONING` | Conditioning |
| Optional | `refiner_model` | `MODEL` | Diffusion model |
| Optional | `refiner_clip` | `CLIP` | Text encoder |
| Optional | `refiner_positive` | `CONDITIONING` | Conditioning |
| Optional | `refiner_negative` | `CONDITIONING` | Conditioning |
| Optional | `bbox_detector` | `BBOX_DETECTOR` | — |
| Optional | `sam_model` | `SAM_MODEL` | — |
| Optional | `segm_detector` | `SEGM_DETECTOR` | — |
| Optional | `detailer_hook` | `DETAILER_HOOK` | — |
| Output 1 | `detailer_pipe` | `DETAILER_PIPE` | — |

<a name="node-84"></a>

### FromBasicPipe

Workflow ID `FromBasicPipe` · Menu `ImpactPack/Pipe`

![FromBasicPipe · wiring diagram](../docs-cn/art/node-084.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `basic_pipe` | `BASIC_PIPE` | — |
| Output 1 | `model` | `MODEL` | Diffusion model |
| Output 2 | `clip` | `CLIP` | Text encoder |
| Output 3 | `vae` | `VAE` | VAE |
| Output 4 | `positive` | `CONDITIONING` | Conditioning |
| Output 5 | `negative` | `CONDITIONING` | Conditioning |

<a name="node-85"></a>

### FromBasicPipe\_v2

Workflow ID `FromBasicPipe_v2` · Menu `ImpactPack/Pipe`

![FromBasicPipe_v2 · wiring diagram](../docs-cn/art/node-085.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `basic_pipe` | `BASIC_PIPE` | — |
| Output 1 | `basic_pipe` | `BASIC_PIPE` | — |
| Output 2 | `model` | `MODEL` | Diffusion model |
| Output 3 | `clip` | `CLIP` | Text encoder |
| Output 4 | `vae` | `VAE` | VAE |
| Output 5 | `positive` | `CONDITIONING` | Conditioning |
| Output 6 | `negative` | `CONDITIONING` | Conditioning |

<a name="node-86"></a>

### FromDetailer (SDXL/pipe)

Workflow ID `FromDetailerPipeSDXL` · Menu `ImpactPack/Pipe`

![FromDetailer (SDXL/pipe) · wiring diagram](../docs-cn/art/node-086.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `detailer_pipe` | `DETAILER_PIPE` | — |
| Output 1 | `detailer_pipe` | `DETAILER_PIPE` | — |
| Output 2 | `model` | `MODEL` | Diffusion model |
| Output 3 | `clip` | `CLIP` | Text encoder |
| Output 4 | `vae` | `VAE` | VAE |
| Output 5 | `positive` | `CONDITIONING` | Conditioning |
| Output 6 | `negative` | `CONDITIONING` | Conditioning |
| Output 7 | `bbox_detector` | `BBOX_DETECTOR` | — |
| Output 8 | `sam_model_opt` | `SAM_MODEL` | — |
| Output 9 | `segm_detector_opt` | `SEGM_DETECTOR` | — |
| Output 10 | `detailer_hook` | `DETAILER_HOOK` | — |
| Output 11 | `refiner_model` | `MODEL` | Diffusion model |
| Output 12 | `refiner_clip` | `CLIP` | Text encoder |
| Output 13 | `refiner_positive` | `CONDITIONING` | Conditioning |
| Output 14 | `refiner_negative` | `CONDITIONING` | Conditioning |

<a name="node-87"></a>

### FromDetailerPipe

Workflow ID `FromDetailerPipe` · Menu `ImpactPack/Pipe`

![FromDetailerPipe · wiring diagram](../docs-cn/art/node-087.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `detailer_pipe` | `DETAILER_PIPE` | — |
| Output 1 | `model` | `MODEL` | Diffusion model |
| Output 2 | `clip` | `CLIP` | Text encoder |
| Output 3 | `vae` | `VAE` | VAE |
| Output 4 | `positive` | `CONDITIONING` | Conditioning |
| Output 5 | `negative` | `CONDITIONING` | Conditioning |
| Output 6 | `bbox_detector` | `BBOX_DETECTOR` | — |
| Output 7 | `sam_model_opt` | `SAM_MODEL` | — |
| Output 8 | `segm_detector_opt` | `SEGM_DETECTOR` | — |
| Output 9 | `detailer_hook` | `DETAILER_HOOK` | — |

<a name="node-88"></a>

### FromDetailerPipe\_v2

Workflow ID `FromDetailerPipe_v2` · Menu `ImpactPack/Pipe`

![FromDetailerPipe_v2 · wiring diagram](../docs-cn/art/node-088.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `detailer_pipe` | `DETAILER_PIPE` | — |
| Output 1 | `detailer_pipe` | `DETAILER_PIPE` | — |
| Output 2 | `model` | `MODEL` | Diffusion model |
| Output 3 | `clip` | `CLIP` | Text encoder |
| Output 4 | `vae` | `VAE` | VAE |
| Output 5 | `positive` | `CONDITIONING` | Conditioning |
| Output 6 | `negative` | `CONDITIONING` | Conditioning |
| Output 7 | `bbox_detector` | `BBOX_DETECTOR` | — |
| Output 8 | `sam_model_opt` | `SAM_MODEL` | — |
| Output 9 | `segm_detector_opt` | `SEGM_DETECTOR` | — |
| Output 10 | `detailer_hook` | `DETAILER_HOOK` | — |

<a name="node-89"></a>

### ToBasicPipe

Workflow ID `ToBasicPipe` · Menu `ImpactPack/Pipe`

![ToBasicPipe · wiring diagram](../docs-cn/art/node-089.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `model` | `MODEL` | Diffusion model |
| Required | `clip` | `CLIP` | Text encoder |
| Required | `vae` | `VAE` | VAE |
| Required | `positive` | `CONDITIONING` | Conditioning |
| Required | `negative` | `CONDITIONING` | Conditioning |
| Output 1 | `basic_pipe` | `BASIC_PIPE` | — |

<a name="node-90"></a>

### ToDetailerPipe

Workflow ID `ToDetailerPipe` · Menu `ImpactPack/Pipe`

![ToDetailerPipe · wiring diagram](../docs-cn/art/node-090.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `model` | `MODEL` | Diffusion model |
| Required | `clip` | `CLIP` | Text encoder |
| Required | `vae` | `VAE` | VAE |
| Required | `positive` | `CONDITIONING` | Conditioning |
| Required | `negative` | `CONDITIONING` | Conditioning |
| Required | `bbox_detector` | `BBOX_DETECTOR` | — |
| Required | `wildcard` | `STRING` | Text |
| Required | `Select to add LoRA` | `COMBO` | Dropdown |
| Required | `Select to add Wildcard` | `COMBO` | Dropdown |
| Optional | `sam_model_opt` | `SAM_MODEL` | — |
| Optional | `segm_detector_opt` | `SEGM_DETECTOR` | — |
| Optional | `detailer_hook` | `DETAILER_HOOK` | — |
| Output 1 | `detailer_pipe` | `DETAILER_PIPE` | — |

[Node index](nodes.md) · [Previous](ports-08.md) · [Next](ports-10.md)
