# Impact Pack · Node reference

[Node index](nodes.md) · [Previous](ports-11.md) · [Next](ports-13.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [NoiseInjectionHookProvider](#node-111) | `NoiseInjectionHookProvider` | 5 / 0 | `PK_HOOK` |
| [PixelKSampleHookCombine](#node-112) | `PixelKSampleHookCombine` | 2 / 0 | `PK_HOOK` |
| [PixelKSampleUpscalerProvider](#node-113) | `PixelKSampleUpscalerProvider` | 13 / 3 | `UPSCALER` |
| [PixelKSampleUpscalerProviderPipe](#node-114) | `PixelKSampleUpscalerProviderPipe` | 10 / 5 | `UPSCALER` |
| [PixelTiledKSampleUpscalerProvider](#node-115) | `PixelTiledKSampleUpscalerProvider` | 14 / 5 | `UPSCALER` |
| [PixelTiledKSampleUpscalerProviderPipe](#node-116) | `PixelTiledKSampleUpscalerProviderPipe` | 11 / 4 | `UPSCALER` |
| [StepsScheduleHookProvider](#node-117) | `StepsScheduleHookProvider` | 2 / 0 | `PK_HOOK` |
| [TwoSamplersForMask Upscaler Provider](#node-118) | `TwoSamplersForMaskUpscalerProvider` | 8 / 5 | `UPSCALER` |
| [TwoSamplersForMask Upscaler Provider (pipe)](#node-119) | `TwoSamplersForMaskUpscalerProviderPipe` | 8 / 5 | `UPSCALER` |
| [UnsamplerHookProvider](#node-120) | `UnsamplerHookProvider` | 11 / 0 | `PK_HOOK` |

<a name="node-111"></a>

### NoiseInjectionHookProvider

Workflow ID `NoiseInjectionHookProvider` · Menu `ImpactPack/Upscale`

![NoiseInjectionHookProvider · wiring diagram](../docs-cn/art/node-111.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `schedule_for_iteration` | `COMBO` | Dropdown |
| Required | `source` | `COMBO` | Dropdown |
| Required | `seed` | `INT` | Integer |
| Required | `start_strength` | `FLOAT` | 0.0 to 200.0 |
| Required | `end_strength` | `FLOAT` | 0.0 to 200.0 |
| Output 1 | `PK_HOOK` | `PK_HOOK` | — |

<a name="node-112"></a>

### PixelKSampleHookCombine

Workflow ID `PixelKSampleHookCombine` · Menu `ImpactPack/Upscale`

![PixelKSampleHookCombine · wiring diagram](../docs-cn/art/node-112.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `hook1` | `PK_HOOK` | — |
| Required | `hook2` | `PK_HOOK` | — |
| Output 1 | `PK_HOOK` | `PK_HOOK` | — |

<a name="node-113"></a>

### PixelKSampleUpscalerProvider

Workflow ID `PixelKSampleUpscalerProvider` · Menu `ImpactPack/Upscale`

![PixelKSampleUpscalerProvider · wiring diagram](../docs-cn/art/node-113.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `scale_method` | `COMBO` | Dropdown |
| Required | `model` | `MODEL` | Diffusion model |
| Required | `vae` | `VAE` | VAE |
| Required | `seed` | `INT` | Integer |
| Required | `steps` | `INT` | 1 to 10000 |
| Required | `cfg` | `FLOAT` | 0.0 to 100.0 |
| Required | `sampler_name` | `COMBO` | Dropdown |
| Required | `scheduler` | `COMBO` | Dropdown |
| Required | `positive` | `CONDITIONING` | Conditioning |
| Required | `negative` | `CONDITIONING` | Conditioning |
| Required | `denoise` | `FLOAT` | 0.0 to 1.0 |
| Required | `use_tiled_vae` | `BOOLEAN` | Boolean |
| Required | `tile_size` | `INT` | 320 to 4096 |
| Optional | `upscale_model_opt` | `UPSCALE_MODEL` | — |
| Optional | `pk_hook_opt` | `PK_HOOK` | — |
| Optional | `scheduler_func_opt` | `SCHEDULER_FUNC` | — |
| Output 1 | `UPSCALER` | `UPSCALER` | — |

<a name="node-114"></a>

### PixelKSampleUpscalerProviderPipe

Workflow ID `PixelKSampleUpscalerProviderPipe` · Menu `ImpactPack/Upscale`

![PixelKSampleUpscalerProviderPipe · wiring diagram](../docs-cn/art/node-114.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `scale_method` | `COMBO` | Dropdown |
| Required | `seed` | `INT` | Integer |
| Required | `steps` | `INT` | 1 to 10000 |
| Required | `cfg` | `FLOAT` | 0.0 to 100.0 |
| Required | `sampler_name` | `COMBO` | Dropdown |
| Required | `scheduler` | `COMBO` | Dropdown |
| Required | `denoise` | `FLOAT` | 0.0 to 1.0 |
| Required | `use_tiled_vae` | `BOOLEAN` | Boolean |
| Required | `basic_pipe` | `BASIC_PIPE` | — |
| Required | `tile_size` | `INT` | 320 to 4096 |
| Optional | `upscale_model_opt` | `UPSCALE_MODEL` | — |
| Optional | `pk_hook_opt` | `PK_HOOK` | — |
| Optional | `scheduler_func_opt` | `SCHEDULER_FUNC` | — |
| Optional | `tile_cnet_opt` | `CONTROL_NET` | ControlNet |
| Optional | `tile_cnet_strength` | `FLOAT` | 0.0 to 1.0 |
| Output 1 | `UPSCALER` | `UPSCALER` | — |

<a name="node-115"></a>

### PixelTiledKSampleUpscalerProvider

Workflow ID `PixelTiledKSampleUpscalerProvider` · Menu `ImpactPack/Upscale`

![PixelTiledKSampleUpscalerProvider · wiring diagram](../docs-cn/art/node-115.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `scale_method` | `COMBO` | Dropdown |
| Required | `model` | `MODEL` | Diffusion model |
| Required | `vae` | `VAE` | VAE |
| Required | `seed` | `INT` | Integer |
| Required | `steps` | `INT` | 1 to 10000 |
| Required | `cfg` | `FLOAT` | 0.0 to 100.0 |
| Required | `sampler_name` | `COMBO` | Dropdown |
| Required | `scheduler` | `COMBO` | Dropdown |
| Required | `positive` | `CONDITIONING` | Conditioning |
| Required | `negative` | `CONDITIONING` | Conditioning |
| Required | `denoise` | `FLOAT` | 0.0 to 1.0 |
| Required | `tile_width` | `INT` | 320 to 16384 |
| Required | `tile_height` | `INT` | 320 to 16384 |
| Required | `tiling_strategy` | `COMBO` | Dropdown |
| Optional | `upscale_model_opt` | `UPSCALE_MODEL` | — |
| Optional | `pk_hook_opt` | `PK_HOOK` | — |
| Optional | `tile_cnet_opt` | `CONTROL_NET` | ControlNet |
| Optional | `tile_cnet_strength` | `FLOAT` | 0.0 to 1.0 |
| Optional | `overlap` | `INT` | 0 to 4096 |
| Output 1 | `UPSCALER` | `UPSCALER` | — |

<a name="node-116"></a>

### PixelTiledKSampleUpscalerProviderPipe

Workflow ID `PixelTiledKSampleUpscalerProviderPipe` · Menu `ImpactPack/Upscale`

![PixelTiledKSampleUpscalerProviderPipe · wiring diagram](../docs-cn/art/node-116.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `scale_method` | `COMBO` | Dropdown |
| Required | `seed` | `INT` | Integer |
| Required | `steps` | `INT` | 1 to 10000 |
| Required | `cfg` | `FLOAT` | 0.0 to 100.0 |
| Required | `sampler_name` | `COMBO` | Dropdown |
| Required | `scheduler` | `COMBO` | Dropdown |
| Required | `denoise` | `FLOAT` | 0.0 to 1.0 |
| Required | `tile_width` | `INT` | 320 to 16384 |
| Required | `tile_height` | `INT` | 320 to 16384 |
| Required | `tiling_strategy` | `COMBO` | Dropdown |
| Required | `basic_pipe` | `BASIC_PIPE` | — |
| Optional | `upscale_model_opt` | `UPSCALE_MODEL` | — |
| Optional | `pk_hook_opt` | `PK_HOOK` | — |
| Optional | `tile_cnet_opt` | `CONTROL_NET` | ControlNet |
| Optional | `tile_cnet_strength` | `FLOAT` | 0.0 to 1.0 |
| Output 1 | `UPSCALER` | `UPSCALER` | — |

<a name="node-117"></a>

### StepsScheduleHookProvider

Workflow ID `StepsScheduleHookProvider` · Menu `ImpactPack/Upscale`

![StepsScheduleHookProvider · wiring diagram](../docs-cn/art/node-117.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `schedule_for_iteration` | `COMBO` | Dropdown |
| Required | `target_steps` | `INT` | 1 to 10000 |
| Output 1 | `PK_HOOK` | `PK_HOOK` | — |

<a name="node-118"></a>

### TwoSamplersForMask Upscaler Provider

Workflow ID `TwoSamplersForMaskUpscalerProvider` · Menu `ImpactPack/Upscale`

![TwoSamplersForMask Upscaler Provider · wiring diagram](../docs-cn/art/node-118.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `scale_method` | `COMBO` | Dropdown |
| Required | `full_sample_schedule` | `COMBO` | Dropdown |
| Required | `use_tiled_vae` | `BOOLEAN` | Boolean |
| Required | `base_sampler` | `KSAMPLER` | — |
| Required | `mask_sampler` | `KSAMPLER` | — |
| Required | `mask` | `MASK` | Mask |
| Required | `vae` | `VAE` | VAE |
| Required | `tile_size` | `INT` | 320 to 4096 |
| Optional | `full_sampler_opt` | `KSAMPLER` | — |
| Optional | `upscale_model_opt` | `UPSCALE_MODEL` | — |
| Optional | `pk_hook_base_opt` | `PK_HOOK` | — |
| Optional | `pk_hook_mask_opt` | `PK_HOOK` | — |
| Optional | `pk_hook_full_opt` | `PK_HOOK` | — |
| Output 1 | `UPSCALER` | `UPSCALER` | — |

<a name="node-119"></a>

### TwoSamplersForMask Upscaler Provider (pipe)

Workflow ID `TwoSamplersForMaskUpscalerProviderPipe` · Menu `ImpactPack/Upscale`

![TwoSamplersForMask Upscaler Provider (pipe) · wiring diagram](../docs-cn/art/node-119.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `scale_method` | `COMBO` | Dropdown |
| Required | `full_sample_schedule` | `COMBO` | Dropdown |
| Required | `use_tiled_vae` | `BOOLEAN` | Boolean |
| Required | `base_sampler` | `KSAMPLER` | — |
| Required | `mask_sampler` | `KSAMPLER` | — |
| Required | `mask` | `MASK` | Mask |
| Required | `basic_pipe` | `BASIC_PIPE` | — |
| Required | `tile_size` | `INT` | 320 to 4096 |
| Optional | `full_sampler_opt` | `KSAMPLER` | — |
| Optional | `upscale_model_opt` | `UPSCALE_MODEL` | — |
| Optional | `pk_hook_base_opt` | `PK_HOOK` | — |
| Optional | `pk_hook_mask_opt` | `PK_HOOK` | — |
| Optional | `pk_hook_full_opt` | `PK_HOOK` | — |
| Output 1 | `UPSCALER` | `UPSCALER` | — |

<a name="node-120"></a>

### UnsamplerHookProvider

Workflow ID `UnsamplerHookProvider` · Menu `ImpactPack/Upscale`

![UnsamplerHookProvider · wiring diagram](../docs-cn/art/node-120.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `model` | `MODEL` | Diffusion model |
| Required | `steps` | `INT` | 1 to 10000 |
| Required | `start_end_at_step` | `INT` | 0 to 10000 |
| Required | `end_end_at_step` | `INT` | 0 to 10000 |
| Required | `cfg` | `FLOAT` | 0.0 to 100.0 |
| Required | `sampler_name` | `COMBO` | Dropdown |
| Required | `scheduler` | `COMBO` | Dropdown |
| Required | `normalize` | `COMBO` | Dropdown |
| Required | `positive` | `CONDITIONING` | Conditioning |
| Required | `negative` | `CONDITIONING` | Conditioning |
| Required | `schedule_for_iteration` | `COMBO` | Dropdown |
| Output 1 | `PK_HOOK` | `PK_HOOK` | — |

[Node index](nodes.md) · [Previous](ports-11.md) · [Next](ports-13.md)
