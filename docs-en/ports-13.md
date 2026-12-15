# Impact Pack · Node reference

[Node index](nodes.md) · [Previous](ports-12.md) · [Next](ports-14.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [Upscaler (SEGS)](#node-121) | `SEGSUpscaler` | 20 / 3 | `IMAGE` |
| [Upscaler (SEGS/pipe)](#node-122) | `SEGSUpscalerPipe` | 16 / 3 | `IMAGE` |
| [Assemble (SEGS)](#node-123) | `ImpactAssembleSEGS` | 2 / 0 | `SEGS` |
| [BlackPatchRetryHookProvider](#node-124) | `BlackPatchRetryHookProvider` | 2 / 0 | `DETAILER_HOOK` |
| [CLIPSegDetectorProvider](#node-125) | `CLIPSegDetectorProvider` | 4 / 0 | `BBOX_DETECTOR` |
| [Combine Conditionings](#node-126) | `ImpactCombineConditionings` | 1 / 0 | `CONDITIONING` |
| [Concat Conditionings](#node-127) | `ImpactConcatConditionings` | 1 / 0 | `CONDITIONING` |
| [ControlNetApply (SEGS)](#node-128) | `ImpactControlNetApplyAdvancedSEGS` | 5 / 3 | `SEGS` |
| [ControlNetApply (SEGS) - DEPRECATED](#node-129) | `ImpactControlNetApplySEGS` | 3 / 2 | `SEGS` |
| [Count Elts in SEGS](#node-130) | `ImpactCount_Elts_in_SEGS` | 1 / 0 | `INT` |

<a name="node-121"></a>

### Upscaler (SEGS)

Workflow ID `SEGSUpscaler` · Menu `ImpactPack/Upscale`

![Upscaler (SEGS) · wiring diagram](../docs-cn/art/node-121.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Required | `segs` | `SEGS` | — |
| Required | `model` | `MODEL` | Diffusion model |
| Required | `clip` | `CLIP` | Text encoder |
| Required | `vae` | `VAE` | VAE |
| Required | `rescale_factor` | `FLOAT` | 0.01 to 100.0 |
| Required | `resampling_method` | `COMBO` | Dropdown |
| Required | `supersample` | `COMBO` | Dropdown |
| Required | `rounding_modulus` | `INT` | 8 to 1024 |
| Required | `seed` | `INT` | Integer |
| Required | `steps` | `INT` | 1 to 10000 |
| Required | `cfg` | `FLOAT` | 0.0 to 100.0 |
| Required | `sampler_name` | `COMBO` | Dropdown |
| Required | `scheduler` | `COMBO` | Dropdown |
| Required | `positive` | `CONDITIONING` | Conditioning |
| Required | `negative` | `CONDITIONING` | Conditioning |
| Required | `denoise` | `FLOAT` | 0.0001 to 1.0 |
| Required | `feather` | `INT` | 0 to 100 |
| Required | `inpaint_model` | `BOOLEAN` | Boolean |
| Required | `noise_mask_feather` | `INT` | 0 to 100 |
| Optional | `upscale_model_opt` | `UPSCALE_MODEL` | — |
| Optional | `upscaler_hook_opt` | `UPSCALER_HOOK` | — |
| Optional | `scheduler_func_opt` | `SCHEDULER_FUNC` | — |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |

<a name="node-122"></a>

### Upscaler (SEGS/pipe)

Workflow ID `SEGSUpscalerPipe` · Menu `ImpactPack/Upscale`

![Upscaler (SEGS/pipe) · wiring diagram](../docs-cn/art/node-122.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Required | `segs` | `SEGS` | — |
| Required | `basic_pipe` | `BASIC_PIPE` | — |
| Required | `rescale_factor` | `FLOAT` | 0.01 to 100.0 |
| Required | `resampling_method` | `COMBO` | Dropdown |
| Required | `supersample` | `COMBO` | Dropdown |
| Required | `rounding_modulus` | `INT` | 8 to 1024 |
| Required | `seed` | `INT` | Integer |
| Required | `steps` | `INT` | 1 to 10000 |
| Required | `cfg` | `FLOAT` | 0.0 to 100.0 |
| Required | `sampler_name` | `COMBO` | Dropdown |
| Required | `scheduler` | `COMBO` | Dropdown |
| Required | `denoise` | `FLOAT` | 0.0001 to 1.0 |
| Required | `feather` | `INT` | 0 to 100 |
| Required | `inpaint_model` | `BOOLEAN` | Boolean |
| Required | `noise_mask_feather` | `INT` | 0 to 100 |
| Optional | `upscale_model_opt` | `UPSCALE_MODEL` | — |
| Optional | `upscaler_hook_opt` | `UPSCALER_HOOK` | — |
| Optional | `scheduler_func_opt` | `SCHEDULER_FUNC` | — |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |

<a name="node-123"></a>

### Assemble (SEGS)

Workflow ID `ImpactAssembleSEGS` · Menu `ImpactPack/Util`

![Assemble (SEGS) · wiring diagram](../docs-cn/art/node-123.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `seg_header` | `SEGS_HEADER` | — |
| Required | `seg_elt` | `SEG_ELT` | — |
| Output 1 | `SEGS` | `SEGS` | — |

<a name="node-124"></a>

### BlackPatchRetryHookProvider

Workflow ID `BlackPatchRetryHookProvider` · Menu `ImpactPack/Util`

![BlackPatchRetryHookProvider · wiring diagram](../docs-cn/art/node-124.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `mean_thresh` | `INT` | 0 to 255 |
| Required | `var_thresh` | `INT` | 0 to 255 |
| Output 1 | `DETAILER_HOOK` | `DETAILER_HOOK` | — |

<a name="node-125"></a>

### CLIPSegDetectorProvider

Workflow ID `CLIPSegDetectorProvider` · Menu `ImpactPack/Util`

![CLIPSegDetectorProvider · wiring diagram](../docs-cn/art/node-125.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `text` | `STRING` | Text |
| Required | `blur` | `FLOAT` | 0 to 15 |
| Required | `threshold` | `FLOAT` | 0 to 1 |
| Required | `dilation_factor` | `INT` | 0 to 10 |
| Output 1 | `BBOX_DETECTOR` | `BBOX_DETECTOR` | — |

<a name="node-126"></a>

### Combine Conditionings

Workflow ID `ImpactCombineConditionings` · Menu `ImpactPack/Util`

![Combine Conditionings · wiring diagram](../docs-cn/art/node-126.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `conditioning1` | `CONDITIONING` | Conditioning |
| Output 1 | `CONDITIONING` | `CONDITIONING` | Conditioning |

<a name="node-127"></a>

### Concat Conditionings

Workflow ID `ImpactConcatConditionings` · Menu `ImpactPack/Util`

![Concat Conditionings · wiring diagram](../docs-cn/art/node-127.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `conditioning1` | `CONDITIONING` | Conditioning |
| Output 1 | `CONDITIONING` | `CONDITIONING` | Conditioning |

<a name="node-128"></a>

### ControlNetApply (SEGS)

Workflow ID `ImpactControlNetApplyAdvancedSEGS` · Menu `ImpactPack/Util`

![ControlNetApply (SEGS) · wiring diagram](../docs-cn/art/node-128.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `segs` | `SEGS` | — |
| Required | `control_net` | `CONTROL_NET` | ControlNet |
| Required | `strength` | `FLOAT` | 0.0 to 10.0 |
| Required | `start_percent` | `FLOAT` | 0.0 to 1.0 |
| Required | `end_percent` | `FLOAT` | 0.0 to 1.0 |
| Optional | `segs_preprocessor` | `SEGS_PREPROCESSOR` | — |
| Optional | `control_image` | `IMAGE` | Image batch |
| Optional | `vae` | `VAE` | VAE |
| Output 1 | `SEGS` | `SEGS` | — |

<a name="node-129"></a>

### ControlNetApply (SEGS) - DEPRECATED

Workflow ID `ImpactControlNetApplySEGS` · Menu `ImpactPack/Util`

![ControlNetApply (SEGS) - DEPRECATED · wiring diagram](../docs-cn/art/node-129.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `segs` | `SEGS` | — |
| Required | `control_net` | `CONTROL_NET` | ControlNet |
| Required | `strength` | `FLOAT` | 0.0 to 10.0 |
| Optional | `segs_preprocessor` | `SEGS_PREPROCESSOR` | — |
| Optional | `control_image` | `IMAGE` | Image batch |
| Output 1 | `SEGS` | `SEGS` | — |

<a name="node-130"></a>

### Count Elts in SEGS

Workflow ID `ImpactCount_Elts_in_SEGS` · Menu `ImpactPack/Util`

![Count Elts in SEGS · wiring diagram](../docs-cn/art/node-130.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `segs` | `SEGS` | — |
| Output 1 | `INT` | `INT` | Integer |

[Node index](nodes.md) · [Previous](ports-12.md) · [Next](ports-14.md)
