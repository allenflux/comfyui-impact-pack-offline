# Impact Pack · Node reference

[Node index](nodes.md) · [Previous](ports-16.md) · [Next](ports-18.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [Preview Bridge (Latent)](#node-161) | `PreviewBridgeLatent` | 3 / 3 | `LATENT` · `MASK` |
| [PreviewDetailerHookProvider](#node-162) | `PreviewDetailerHookProvider` | 1 / 0 | `DETAILER_HOOK` · `UPSCALER_HOOK` |
| [Reencode Latent](#node-163) | `ReencodeLatent` | 5 / 1 | `LATENT` |
| [Reencode Latent (pipe)](#node-164) | `ReencodeLatentPipe` | 4 / 0 | `LATENT` |
| [Remove Image from SEGS](#node-165) | `RemoveImageFromSEGS` | 1 / 0 | `SEGS` |
| [Remove Noise Mask](#node-166) | `RemoveNoiseMask` | 1 / 0 | `LATENT` |
| [ScaleBy BBOX (SEG\_ELT)](#node-167) | `ImpactScaleBy_BBOX_SEG_ELT` | 2 / 0 | `SEG_ELT` |
| [SEGS Assign (label)](#node-168) | `ImpactSEGSLabelAssign` | 2 / 0 | `SEGS` |
| [SEGS Concat](#node-169) | `ImpactSEGSConcat` | 1 / 0 | `SEGS` |
| [SEGS Filter (intersection)](#node-170) | `ImpactSEGSIntersectionFilter` | 3 / 0 | `SEGS` |

<a name="node-161"></a>

### Preview Bridge (Latent)

Workflow ID `PreviewBridgeLatent` · Menu `ImpactPack/Util`

![Preview Bridge (Latent) · wiring diagram](../docs-cn/art/node-161.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `latent` | `LATENT` | Latent samples |
| Required | `image` | `STRING` | Text |
| Required | `preview_method` | `COMBO` | Dropdown |
| Optional | `vae_opt` | `VAE` | VAE |
| Optional | `block` | `BOOLEAN` | Boolean |
| Optional | `restore_mask` | `COMBO` | Dropdown |
| Output 1 | `LATENT` | `LATENT` | Latent samples |
| Output 2 | `MASK` | `MASK` | Mask |

This node can serve as a workflow output.

<a name="node-162"></a>

### PreviewDetailerHookProvider

Workflow ID `PreviewDetailerHookProvider` · Menu `ImpactPack/Util`

![PreviewDetailerHookProvider · wiring diagram](../docs-cn/art/node-162.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `quality` | `INT` | 20 to 100 |
| Output 1 | `DETAILER_HOOK` | `DETAILER_HOOK` | — |
| Output 2 | `UPSCALER_HOOK` | `UPSCALER_HOOK` | — |

<a name="node-163"></a>

### Reencode Latent

Workflow ID `ReencodeLatent` · Menu `ImpactPack/Util`

![Reencode Latent · wiring diagram](../docs-cn/art/node-163.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `samples` | `LATENT` | Latent samples |
| Required | `tile_mode` | `COMBO` | Dropdown |
| Required | `input_vae` | `VAE` | VAE |
| Required | `output_vae` | `VAE` | VAE |
| Required | `tile_size` | `INT` | 320 to 4096 |
| Optional | `overlap` | `INT` | 0 to 4096 |
| Output 1 | `LATENT` | `LATENT` | Latent samples |

<a name="node-164"></a>

### Reencode Latent (pipe)

Workflow ID `ReencodeLatentPipe` · Menu `ImpactPack/Util`

![Reencode Latent (pipe) · wiring diagram](../docs-cn/art/node-164.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `samples` | `LATENT` | Latent samples |
| Required | `tile_mode` | `COMBO` | Dropdown |
| Required | `input_basic_pipe` | `BASIC_PIPE` | — |
| Required | `output_basic_pipe` | `BASIC_PIPE` | — |
| Output 1 | `LATENT` | `LATENT` | Latent samples |

<a name="node-165"></a>

### Remove Image from SEGS

Workflow ID `RemoveImageFromSEGS` · Menu `ImpactPack/Util`

![Remove Image from SEGS · wiring diagram](../docs-cn/art/node-165.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `segs` | `SEGS` | — |
| Output 1 | `SEGS` | `SEGS` | — |

<a name="node-166"></a>

### Remove Noise Mask

Workflow ID `RemoveNoiseMask` · Menu `ImpactPack/Util`

![Remove Noise Mask · wiring diagram](../docs-cn/art/node-166.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `samples` | `LATENT` | Latent samples |
| Output 1 | `LATENT` | `LATENT` | Latent samples |

<a name="node-167"></a>

### ScaleBy BBOX (SEG\_ELT)

Workflow ID `ImpactScaleBy_BBOX_SEG_ELT` · Menu `ImpactPack/Util`

![ScaleBy BBOX (SEG_ELT) · wiring diagram](../docs-cn/art/node-167.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `seg` | `SEG_ELT` | — |
| Required | `scale_by` | `FLOAT` | 0.01 to 8.0 |
| Output 1 | `SEG_ELT` | `SEG_ELT` | — |

<a name="node-168"></a>

### SEGS Assign (label)

Workflow ID `ImpactSEGSLabelAssign` · Menu `ImpactPack/Util`

![SEGS Assign (label) · wiring diagram](../docs-cn/art/node-168.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `segs` | `SEGS` | — |
| Required | `labels` | `STRING` | Text |
| Output 1 | `SEGS` | `SEGS` | — |

<a name="node-169"></a>

### SEGS Concat

Workflow ID `ImpactSEGSConcat` · Menu `ImpactPack/Util`

![SEGS Concat · wiring diagram](../docs-cn/art/node-169.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `segs1` | `SEGS` | — |
| Output 1 | `SEGS` | `SEGS` | — |

<a name="node-170"></a>

### SEGS Filter (intersection)

Workflow ID `ImpactSEGSIntersectionFilter` · Menu `ImpactPack/Util`

![SEGS Filter (intersection) · wiring diagram](../docs-cn/art/node-170.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `segs1` | `SEGS` | — |
| Required | `segs2` | `SEGS` | — |
| Required | `ioa_threshold` | `FLOAT` | 0.0 to 1.0 |
| Output 1 | `filtered_SEGS` | `SEGS` | — |

[Node index](nodes.md) · [Previous](ports-16.md) · [Next](ports-18.md)
