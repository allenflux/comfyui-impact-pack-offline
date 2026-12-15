# Impact Pack · Node reference

[Node index](nodes.md) · [Previous](ports-10.md) · [Next](ports-12.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [TwoAdvancedSamplersForMask](#node-101) | `TwoAdvancedSamplersForMask` | 8 / 0 | `LATENT` |
| [TwoSamplersForMask](#node-102) | `TwoSamplersForMask` | 4 / 0 | `LATENT` |
| [FaceDetailer](#node-103) | `FaceDetailer` | 31 / 8 | `IMAGE` · `MASK` · `DETAILER_PIPE` |
| [FaceDetailer (pipe)](#node-104) | `FaceDetailerPipe` | 26 / 5 | `IMAGE` · `MASK` · `DETAILER_PIPE` |
| [CfgScheduleHookProvider](#node-105) | `CfgScheduleHookProvider` | 2 / 0 | `PK_HOOK` |
| [DenoiseScheduleHookProvider](#node-106) | `DenoiseScheduleHookProvider` | 2 / 0 | `PK_HOOK` |
| [DetailerHookCombine](#node-107) | `DetailerHookCombine` | 2 / 0 | `DETAILER_HOOK` |
| [Iterative Upscale (Image)](#node-108) | `IterativeImageUpscale` | 8 / 0 | `IMAGE` |
| [Iterative Upscale (Latent/on Pixel Space)](#node-109) | `IterativeLatentUpscale` | 7 / 0 | `LATENT` · `VAE` |
| [Latent Scale (on Pixel Space)](#node-110) | `LatentPixelScale` | 5 / 1 | `LATENT` · `IMAGE` |

<a name="node-101"></a>

### TwoAdvancedSamplersForMask

Workflow ID `TwoAdvancedSamplersForMask` · Menu `ImpactPack/Sampler`

![TwoAdvancedSamplersForMask · wiring diagram](../docs-cn/art/node-101.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `seed` | `INT` | Integer |
| Required | `steps` | `INT` | 1 to 10000 |
| Required | `denoise` | `FLOAT` | 0.0 to 1.0 |
| Required | `samples` | `LATENT` | Latent samples |
| Required | `base_sampler` | `KSAMPLER_ADVANCED` | — |
| Required | `mask_sampler` | `KSAMPLER_ADVANCED` | — |
| Required | `mask` | `MASK` | Mask |
| Required | `overlap_factor` | `INT` | 0 to 10000 |
| Output 1 | `LATENT` | `LATENT` | Latent samples |

<a name="node-102"></a>

### TwoSamplersForMask

Workflow ID `TwoSamplersForMask` · Menu `ImpactPack/Sampler`

![TwoSamplersForMask · wiring diagram](../docs-cn/art/node-102.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `latent_image` | `LATENT` | Latent samples |
| Required | `base_sampler` | `KSAMPLER` | — |
| Required | `mask_sampler` | `KSAMPLER` | — |
| Required | `mask` | `MASK` | Mask |
| Output 1 | `LATENT` | `LATENT` | Latent samples |

<a name="node-103"></a>

### FaceDetailer

Workflow ID `FaceDetailer` · Menu `ImpactPack/Simple`

![FaceDetailer · wiring diagram](../docs-cn/art/node-103.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Required | `model` | `MODEL` | Diffusion model |
| Required | `clip` | `CLIP` | Text encoder |
| Required | `vae` | `VAE` | VAE |
| Required | `guide_size` | `FLOAT` | 64 to 16384 |
| Required | `guide_size_for` | `BOOLEAN` | Boolean |
| Required | `max_size` | `FLOAT` | 64 to 16384 |
| Required | `seed` | `INT` | Integer |
| Required | `steps` | `INT` | 1 to 10000 |
| Required | `cfg` | `FLOAT` | 0.0 to 100.0 |
| Required | `sampler_name` | `COMBO` | Dropdown |
| Required | `scheduler` | `COMBO` | Dropdown |
| Required | `positive` | `CONDITIONING` | Conditioning |
| Required | `negative` | `CONDITIONING` | Conditioning |
| Required | `denoise` | `FLOAT` | 0.0001 to 1.0 |
| Required | `feather` | `INT` | 0 to 100 |
| Required | `noise_mask` | `BOOLEAN` | Boolean |
| Required | `force_inpaint` | `BOOLEAN` | Boolean |
| Required | `bbox_threshold` | `FLOAT` | 0.0 to 1.0 |
| Required | `bbox_dilation` | `INT` | -512 to 512 |
| Required | `bbox_crop_factor` | `FLOAT` | 1.0 to 10 |
| Required | `sam_detection_hint` | `COMBO` | Dropdown |
| Required | `sam_dilation` | `INT` | -512 to 512 |
| Required | `sam_threshold` | `FLOAT` | 0.0 to 1.0 |
| Required | `sam_bbox_expansion` | `INT` | 0 to 1000 |
| Required | `sam_mask_hint_threshold` | `FLOAT` | 0.0 to 1.0 |
| Required | `sam_mask_hint_use_negative` | `COMBO` | Dropdown |
| Required | `drop_size` | `INT` | 1 to 16384 |
| Required | `bbox_detector` | `BBOX_DETECTOR` | — |
| Required | `wildcard` | `STRING` | Text |
| Required | `cycle` | `INT` | 1 to 10 |
| Optional | `sam_model_opt` | `SAM_MODEL` | — |
| Optional | `segm_detector_opt` | `SEGM_DETECTOR` | — |
| Optional | `detailer_hook` | `DETAILER_HOOK` | — |
| Optional | `inpaint_model` | `BOOLEAN` | Boolean |
| Optional | `noise_mask_feather` | `INT` | 0 to 100 |
| Optional | `scheduler_func_opt` | `SCHEDULER_FUNC` | — |
| Optional | `tiled_encode` | `BOOLEAN` | Boolean |
| Optional | `tiled_decode` | `BOOLEAN` | Boolean |
| Output 1 | `image` | `IMAGE` | Image batch |
| Output 2 | `cropped_refined` | `IMAGE` | List |
| Output 3 | `cropped_enhanced_alpha` | `IMAGE` | List |
| Output 4 | `mask` | `MASK` | Mask |
| Output 5 | `detailer_pipe` | `DETAILER_PIPE` | — |
| Output 6 | `cnet_images` | `IMAGE` | List |

<a name="node-104"></a>

### FaceDetailer (pipe)

Workflow ID `FaceDetailerPipe` · Menu `ImpactPack/Simple`

![FaceDetailer (pipe) · wiring diagram](../docs-cn/art/node-104.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Required | `detailer_pipe` | `DETAILER_PIPE` | — |
| Required | `guide_size` | `FLOAT` | 64 to 16384 |
| Required | `guide_size_for` | `BOOLEAN` | Boolean |
| Required | `max_size` | `FLOAT` | 64 to 16384 |
| Required | `seed` | `INT` | Integer |
| Required | `steps` | `INT` | 1 to 10000 |
| Required | `cfg` | `FLOAT` | 0.0 to 100.0 |
| Required | `sampler_name` | `COMBO` | Dropdown |
| Required | `scheduler` | `COMBO` | Dropdown |
| Required | `denoise` | `FLOAT` | 0.0001 to 1.0 |
| Required | `feather` | `INT` | 0 to 100 |
| Required | `noise_mask` | `BOOLEAN` | Boolean |
| Required | `force_inpaint` | `BOOLEAN` | Boolean |
| Required | `bbox_threshold` | `FLOAT` | 0.0 to 1.0 |
| Required | `bbox_dilation` | `INT` | -512 to 512 |
| Required | `bbox_crop_factor` | `FLOAT` | 1.0 to 10 |
| Required | `sam_detection_hint` | `COMBO` | Dropdown |
| Required | `sam_dilation` | `INT` | -512 to 512 |
| Required | `sam_threshold` | `FLOAT` | 0.0 to 1.0 |
| Required | `sam_bbox_expansion` | `INT` | 0 to 1000 |
| Required | `sam_mask_hint_threshold` | `FLOAT` | 0.0 to 1.0 |
| Required | `sam_mask_hint_use_negative` | `COMBO` | Dropdown |
| Required | `drop_size` | `INT` | 1 to 16384 |
| Required | `refiner_ratio` | `FLOAT` | 0.0 to 1.0 |
| Required | `cycle` | `INT` | 1 to 10 |
| Optional | `inpaint_model` | `BOOLEAN` | Boolean |
| Optional | `noise_mask_feather` | `INT` | 0 to 100 |
| Optional | `scheduler_func_opt` | `SCHEDULER_FUNC` | — |
| Optional | `tiled_encode` | `BOOLEAN` | Boolean |
| Optional | `tiled_decode` | `BOOLEAN` | Boolean |
| Output 1 | `image` | `IMAGE` | Image batch |
| Output 2 | `cropped_refined` | `IMAGE` | List |
| Output 3 | `cropped_enhanced_alpha` | `IMAGE` | List |
| Output 4 | `mask` | `MASK` | Mask |
| Output 5 | `detailer_pipe` | `DETAILER_PIPE` | — |
| Output 6 | `cnet_images` | `IMAGE` | List |

<a name="node-105"></a>

### CfgScheduleHookProvider

Workflow ID `CfgScheduleHookProvider` · Menu `ImpactPack/Upscale`

![CfgScheduleHookProvider · wiring diagram](../docs-cn/art/node-105.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `schedule_for_iteration` | `COMBO` | Dropdown |
| Required | `target_cfg` | `FLOAT` | 0.0 to 100.0 |
| Output 1 | `PK_HOOK` | `PK_HOOK` | — |

<a name="node-106"></a>

### DenoiseScheduleHookProvider

Workflow ID `DenoiseScheduleHookProvider` · Menu `ImpactPack/Upscale`

![DenoiseScheduleHookProvider · wiring diagram](../docs-cn/art/node-106.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `schedule_for_iteration` | `COMBO` | Dropdown |
| Required | `target_denoise` | `FLOAT` | 0.0 to 1.0 |
| Output 1 | `PK_HOOK` | `PK_HOOK` | — |

<a name="node-107"></a>

### DetailerHookCombine

Workflow ID `DetailerHookCombine` · Menu `ImpactPack/Upscale`

![DetailerHookCombine · wiring diagram](../docs-cn/art/node-107.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `hook1` | `DETAILER_HOOK` | — |
| Required | `hook2` | `DETAILER_HOOK` | — |
| Output 1 | `DETAILER_HOOK` | `DETAILER_HOOK` | — |

<a name="node-108"></a>

### Iterative Upscale (Image)

Workflow ID `IterativeImageUpscale` · Menu `ImpactPack/Upscale`

![Iterative Upscale (Image) · wiring diagram](../docs-cn/art/node-108.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `pixels` | `IMAGE` | Image batch |
| Required | `upscale_factor` | `FLOAT` | 1 to 10000 |
| Required | `steps` | `INT` | 1 to 10000 |
| Required | `temp_prefix` | `STRING` | Text |
| Required | `upscaler` | `UPSCALER` | — |
| Required | `vae` | `VAE` | VAE |
| Required | `step_mode` | `COMBO` | Dropdown |
| Required | `vae_compression` | `INT` | 0 to 256 |
| Output 1 | `image` | `IMAGE` | Image batch |

<a name="node-109"></a>

### Iterative Upscale (Latent/on Pixel Space)

Workflow ID `IterativeLatentUpscale` · Menu `ImpactPack/Upscale`

![Iterative Upscale (Latent/on Pixel Space) · wiring diagram](../docs-cn/art/node-109.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `samples` | `LATENT` | Latent samples |
| Required | `upscale_factor` | `FLOAT` | 1 to 10000 |
| Required | `steps` | `INT` | 1 to 10000 |
| Required | `temp_prefix` | `STRING` | Text |
| Required | `upscaler` | `UPSCALER` | — |
| Required | `step_mode` | `COMBO` | Dropdown |
| Required | `vae_compression` | `INT` | 0 to 256 |
| Output 1 | `latent` | `LATENT` | Latent samples |
| Output 2 | `vae` | `VAE` | VAE |

<a name="node-110"></a>

### Latent Scale (on Pixel Space)

Workflow ID `LatentPixelScale` · Menu `ImpactPack/Upscale`

![Latent Scale (on Pixel Space) · wiring diagram](../docs-cn/art/node-110.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `samples` | `LATENT` | Latent samples |
| Required | `scale_method` | `COMBO` | Dropdown |
| Required | `scale_factor` | `FLOAT` | 0.1 to 10000 |
| Required | `vae` | `VAE` | VAE |
| Required | `use_tiled_vae` | `BOOLEAN` | Boolean |
| Optional | `upscale_model_opt` | `UPSCALE_MODEL` | — |
| Output 1 | `LATENT` | `LATENT` | Latent samples |
| Output 2 | `IMAGE` | `IMAGE` | Image batch |

[Node index](nodes.md) · [Previous](ports-10.md) · [Next](ports-12.md)
