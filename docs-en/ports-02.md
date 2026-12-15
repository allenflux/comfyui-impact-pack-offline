# Impact Pack · Node reference

[Node index](nodes.md) · [Previous](ports-01.md) · [Next](ports-03.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [Detailer For Video (SEGS/pipe)](#node-11) | `DetailerForEachPipeForAnimateDiff` | 14 / 4 | `IMAGE` · `SEGS` · `BASIC_PIPE` |
| [DetailerDebug (SEGS)](#node-12) | `DetailerForEachDebug` | 21 / 6 | `IMAGE` |
| [DetailerDebug (SEGS/pipe)](#node-13) | `DetailerForEachDebugPipe` | 18 / 7 | `IMAGE` · `SEGS` · `BASIC_PIPE` |
| [MaskDetailer (pipe)](#node-14) | `MaskDetailerPipe` | 19 / 7 | `IMAGE` · `BASIC_PIPE` |
| [NoiseInjectionDetailerHookProvider](#node-15) | `NoiseInjectionDetailerHookProvider` | 5 / 0 | `DETAILER_HOOK` |
| [SEGSDetailer](#node-16) | `SEGSDetailer` | 17 / 4 | `SEGS` · `IMAGE` |
| [SEGSDetailer For Video (SEGS/pipe)](#node-17) | `SEGSDetailerForAnimateDiff` | 13 / 3 | `SEGS` · `IMAGE` |
| [SEGSPaste](#node-18) | `SEGSPaste` | 4 / 1 | `IMAGE` |
| [UnsamplerDetailerHookProvider](#node-19) | `UnsamplerDetailerHookProvider` | 11 / 0 | `DETAILER_HOOK` |
| [VariationNoiseDetailerHookProvider](#node-20) | `VariationNoiseDetailerHookProvider` | 2 / 0 | `DETAILER_HOOK` |

<a name="node-11"></a>

### Detailer For Video (SEGS/pipe)

Workflow ID `DetailerForEachPipeForAnimateDiff` · Menu `ImpactPack/Detailer`

![Detailer For Video (SEGS/pipe) · wiring diagram](../docs-cn/art/node-011.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image_frames` | `IMAGE` | Image batch |
| Required | `segs` | `SEGS` | — |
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
| Required | `basic_pipe` | `BASIC_PIPE` | — |
| Required | `refiner_ratio` | `FLOAT` | 0.0 to 1.0 |
| Optional | `detailer_hook` | `DETAILER_HOOK` | — |
| Optional | `refiner_basic_pipe_opt` | `BASIC_PIPE` | — |
| Optional | `noise_mask_feather` | `INT` | 0 to 100 |
| Optional | `scheduler_func_opt` | `SCHEDULER_FUNC` | — |
| Output 1 | `image` | `IMAGE` | Image batch |
| Output 2 | `segs` | `SEGS` | — |
| Output 3 | `basic_pipe` | `BASIC_PIPE` | — |
| Output 4 | `cnet_images` | `IMAGE` | List |

<a name="node-12"></a>

### DetailerDebug (SEGS)

Workflow ID `DetailerForEachDebug` · Menu `ImpactPack/Detailer`

![DetailerDebug (SEGS) · wiring diagram](../docs-cn/art/node-012.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Required | `segs` | `SEGS` | — |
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
| Required | `wildcard` | `STRING` | Text |
| Required | `cycle` | `INT` | 1 to 10 |
| Optional | `detailer_hook` | `DETAILER_HOOK` | — |
| Optional | `inpaint_model` | `BOOLEAN` | Boolean |
| Optional | `noise_mask_feather` | `INT` | 0 to 100 |
| Optional | `scheduler_func_opt` | `SCHEDULER_FUNC` | — |
| Optional | `tiled_encode` | `BOOLEAN` | Boolean |
| Optional | `tiled_decode` | `BOOLEAN` | Boolean |
| Output 1 | `image` | `IMAGE` | Image batch |
| Output 2 | `cropped` | `IMAGE` | List |
| Output 3 | `cropped_refined` | `IMAGE` | List |
| Output 4 | `cropped_refined_alpha` | `IMAGE` | List |
| Output 5 | `cnet_images` | `IMAGE` | List |

<a name="node-13"></a>

### DetailerDebug (SEGS/pipe)

Workflow ID `DetailerForEachDebugPipe` · Menu `ImpactPack/Detailer`

![DetailerDebug (SEGS/pipe) · wiring diagram](../docs-cn/art/node-013.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Required | `segs` | `SEGS` | — |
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
| Required | `basic_pipe` | `BASIC_PIPE` | — |
| Required | `wildcard` | `STRING` | Text |
| Required | `refiner_ratio` | `FLOAT` | 0.0 to 1.0 |
| Required | `cycle` | `INT` | 1 to 10 |
| Optional | `detailer_hook` | `DETAILER_HOOK` | — |
| Optional | `refiner_basic_pipe_opt` | `BASIC_PIPE` | — |
| Optional | `inpaint_model` | `BOOLEAN` | Boolean |
| Optional | `noise_mask_feather` | `INT` | 0 to 100 |
| Optional | `scheduler_func_opt` | `SCHEDULER_FUNC` | — |
| Optional | `tiled_encode` | `BOOLEAN` | Boolean |
| Optional | `tiled_decode` | `BOOLEAN` | Boolean |
| Output 1 | `image` | `IMAGE` | Image batch |
| Output 2 | `segs` | `SEGS` | — |
| Output 3 | `basic_pipe` | `BASIC_PIPE` | — |
| Output 4 | `cropped` | `IMAGE` | List |
| Output 5 | `cropped_refined` | `IMAGE` | List |
| Output 6 | `cropped_refined_alpha` | `IMAGE` | List |
| Output 7 | `cnet_images` | `IMAGE` | List |

<a name="node-14"></a>

### MaskDetailer (pipe)

Workflow ID `MaskDetailerPipe` · Menu `ImpactPack/Detailer`

![MaskDetailer (pipe) · wiring diagram](../docs-cn/art/node-014.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Required | `mask` | `MASK` | Mask |
| Required | `basic_pipe` | `BASIC_PIPE` | — |
| Required | `guide_size` | `FLOAT` | 64 to 16384 |
| Required | `guide_size_for` | `BOOLEAN` | Boolean |
| Required | `max_size` | `FLOAT` | 64 to 16384 |
| Required | `mask_mode` | `BOOLEAN` | Boolean |
| Required | `seed` | `INT` | Integer |
| Required | `steps` | `INT` | 1 to 10000 |
| Required | `cfg` | `FLOAT` | 0.0 to 100.0 |
| Required | `sampler_name` | `COMBO` | Dropdown |
| Required | `scheduler` | `COMBO` | Dropdown |
| Required | `denoise` | `FLOAT` | 0.0001 to 1.0 |
| Required | `feather` | `INT` | 0 to 100 |
| Required | `crop_factor` | `FLOAT` | 1.0 to 10 |
| Required | `drop_size` | `INT` | 1 to 16384 |
| Required | `refiner_ratio` | `FLOAT` | 0.0 to 1.0 |
| Required | `batch_size` | `INT` | 1 to 100 |
| Required | `cycle` | `INT` | 1 to 10 |
| Optional | `refiner_basic_pipe_opt` | `BASIC_PIPE` | — |
| Optional | `detailer_hook` | `DETAILER_HOOK` | — |
| Optional | `inpaint_model` | `BOOLEAN` | Boolean |
| Optional | `noise_mask_feather` | `INT` | 0 to 100 |
| Optional | `bbox_fill` | `BOOLEAN` | Boolean |
| Optional | `contour_fill` | `BOOLEAN` | Boolean |
| Optional | `scheduler_func_opt` | `SCHEDULER_FUNC` | — |
| Output 1 | `image` | `IMAGE` | Image batch |
| Output 2 | `cropped_refined` | `IMAGE` | List |
| Output 3 | `cropped_enhanced_alpha` | `IMAGE` | List |
| Output 4 | `basic_pipe` | `BASIC_PIPE` | — |
| Output 5 | `refiner_basic_pipe_opt` | `BASIC_PIPE` | — |

<a name="node-15"></a>

### NoiseInjectionDetailerHookProvider

Workflow ID `NoiseInjectionDetailerHookProvider` · Menu `ImpactPack/Detailer`

![NoiseInjectionDetailerHookProvider · wiring diagram](../docs-cn/art/node-015.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `schedule_for_cycle` | `COMBO` | Dropdown |
| Required | `source` | `COMBO` | Dropdown |
| Required | `seed` | `INT` | Integer |
| Required | `start_strength` | `FLOAT` | 0.0 to 200.0 |
| Required | `end_strength` | `FLOAT` | 0.0 to 200.0 |
| Output 1 | `DETAILER_HOOK` | `DETAILER_HOOK` | — |

<a name="node-16"></a>

### SEGSDetailer

Workflow ID `SEGSDetailer` · Menu `ImpactPack/Detailer`

![SEGSDetailer · wiring diagram](../docs-cn/art/node-016.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Required | `segs` | `SEGS` | — |
| Required | `guide_size` | `FLOAT` | 64 to 16384 |
| Required | `guide_size_for` | `BOOLEAN` | Boolean |
| Required | `max_size` | `FLOAT` | 64 to 16384 |
| Required | `seed` | `INT` | Integer |
| Required | `steps` | `INT` | 1 to 10000 |
| Required | `cfg` | `FLOAT` | 0.0 to 100.0 |
| Required | `sampler_name` | `COMBO` | Dropdown |
| Required | `scheduler` | `COMBO` | Dropdown |
| Required | `denoise` | `FLOAT` | 0.0001 to 1.0 |
| Required | `noise_mask` | `BOOLEAN` | Boolean |
| Required | `force_inpaint` | `BOOLEAN` | Boolean |
| Required | `basic_pipe` | `BASIC_PIPE` | — |
| Required | `refiner_ratio` | `FLOAT` | 0.0 to 1.0 |
| Required | `batch_size` | `INT` | 1 to 100 |
| Required | `cycle` | `INT` | 1 to 10 |
| Optional | `refiner_basic_pipe_opt` | `BASIC_PIPE` | — |
| Optional | `inpaint_model` | `BOOLEAN` | Boolean |
| Optional | `noise_mask_feather` | `INT` | 0 to 100 |
| Optional | `scheduler_func_opt` | `SCHEDULER_FUNC` | — |
| Output 1 | `segs` | `SEGS` | — |
| Output 2 | `cnet_images` | `IMAGE` | List |

<a name="node-17"></a>

### SEGSDetailer For Video (SEGS/pipe)

Workflow ID `SEGSDetailerForAnimateDiff` · Menu `ImpactPack/Detailer`

![SEGSDetailer For Video (SEGS/pipe) · wiring diagram](../docs-cn/art/node-017.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image_frames` | `IMAGE` | Image batch |
| Required | `segs` | `SEGS` | — |
| Required | `guide_size` | `FLOAT` | 64 to 16384 |
| Required | `guide_size_for` | `BOOLEAN` | Boolean |
| Required | `max_size` | `FLOAT` | 64 to 16384 |
| Required | `seed` | `INT` | Integer |
| Required | `steps` | `INT` | 1 to 10000 |
| Required | `cfg` | `FLOAT` | 0.0 to 100.0 |
| Required | `sampler_name` | `COMBO` | Dropdown |
| Required | `scheduler` | `COMBO` | Dropdown |
| Required | `denoise` | `FLOAT` | 0.0001 to 1.0 |
| Required | `basic_pipe` | `BASIC_PIPE` | — |
| Required | `refiner_ratio` | `FLOAT` | 0.0 to 1.0 |
| Optional | `refiner_basic_pipe_opt` | `BASIC_PIPE` | — |
| Optional | `noise_mask_feather` | `INT` | 0 to 100 |
| Optional | `scheduler_func_opt` | `SCHEDULER_FUNC` | — |
| Output 1 | `segs` | `SEGS` | — |
| Output 2 | `cnet_images` | `IMAGE` | List |

<a name="node-18"></a>

### SEGSPaste

Workflow ID `SEGSPaste` · Menu `ImpactPack/Detailer`

![SEGSPaste · wiring diagram](../docs-cn/art/node-018.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Required | `segs` | `SEGS` | — |
| Required | `feather` | `INT` | 0 to 100 |
| Required | `alpha` | `INT` | 0 to 255 |
| Optional | `ref_image_opt` | `IMAGE` | Image batch |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |

<a name="node-19"></a>

### UnsamplerDetailerHookProvider

Workflow ID `UnsamplerDetailerHookProvider` · Menu `ImpactPack/Detailer`

![UnsamplerDetailerHookProvider · wiring diagram](../docs-cn/art/node-019.svg)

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
| Required | `schedule_for_cycle` | `COMBO` | Dropdown |
| Output 1 | `DETAILER_HOOK` | `DETAILER_HOOK` | — |

<a name="node-20"></a>

### VariationNoiseDetailerHookProvider

Workflow ID `VariationNoiseDetailerHookProvider` · Menu `ImpactPack/Detailer`

![VariationNoiseDetailerHookProvider · wiring diagram](../docs-cn/art/node-020.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `seed` | `INT` | Integer |
| Required | `strength` | `FLOAT` | 0.0 to 1.0 |
| Output 1 | `DETAILER_HOOK` | `DETAILER_HOOK` | — |

[Node index](nodes.md) · [Previous](ports-01.md) · [Next](ports-03.md)
