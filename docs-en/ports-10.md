# Impact Pack · Node reference

[Node index](nodes.md) · [Previous](ports-09.md) · [Next](ports-11.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [ToDetailerPipeSDXL](#node-91) | `ToDetailerPipeSDXL` | 13 / 3 | `DETAILER_PIPE` |
| [ImpactWildcardEncode](#node-92) | `ImpactWildcardEncode` | 8 / 0 | `MODEL` · `CLIP` · `CONDITIONING` … |
| [ImpactWildcardProcessor](#node-93) | `ImpactWildcardProcessor` | 5 / 0 | `STRING` |
| [CombineRegionalPrompts](#node-94) | `CombineRegionalPrompts` | 1 / 0 | `REGIONAL_PROMPTS` |
| [RegionalPrompt](#node-95) | `RegionalPrompt` | 2 / 3 | `REGIONAL_PROMPTS` |
| [RegionalSampler](#node-96) | `RegionalSampler` | 14 / 0 | `LATENT` |
| [RegionalSamplerAdvanced](#node-97) | `RegionalSamplerAdvanced` | 14 / 0 | `LATENT` |
| [KSamplerAdvancedProvider](#node-98) | `KSamplerAdvancedProvider` | 5 / 2 | `KSAMPLER_ADVANCED` |
| [KSamplerProvider](#node-99) | `KSamplerProvider` | 7 / 1 | `KSAMPLER` |
| [TiledKSamplerProvider](#node-100) | `TiledKSamplerProvider` | 10 / 0 | `KSAMPLER` |

<a name="node-91"></a>

### ToDetailerPipeSDXL

Workflow ID `ToDetailerPipeSDXL` · Menu `ImpactPack/Pipe`

![ToDetailerPipeSDXL · wiring diagram](../docs-cn/art/node-091.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `model` | `MODEL` | Diffusion model |
| Required | `clip` | `CLIP` | Text encoder |
| Required | `vae` | `VAE` | VAE |
| Required | `positive` | `CONDITIONING` | Conditioning |
| Required | `negative` | `CONDITIONING` | Conditioning |
| Required | `refiner_model` | `MODEL` | Diffusion model |
| Required | `refiner_clip` | `CLIP` | Text encoder |
| Required | `refiner_positive` | `CONDITIONING` | Conditioning |
| Required | `refiner_negative` | `CONDITIONING` | Conditioning |
| Required | `bbox_detector` | `BBOX_DETECTOR` | — |
| Required | `wildcard` | `STRING` | Text |
| Required | `Select to add LoRA` | `COMBO` | Dropdown |
| Required | `Select to add Wildcard` | `COMBO` | Dropdown |
| Optional | `sam_model_opt` | `SAM_MODEL` | — |
| Optional | `segm_detector_opt` | `SEGM_DETECTOR` | — |
| Optional | `detailer_hook` | `DETAILER_HOOK` | — |
| Output 1 | `detailer_pipe` | `DETAILER_PIPE` | — |

<a name="node-92"></a>

### ImpactWildcardEncode

Workflow ID `ImpactWildcardEncode` · Menu `ImpactPack/Prompt`

![ImpactWildcardEncode · wiring diagram](../docs-cn/art/node-092.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `model` | `MODEL` | Diffusion model |
| Required | `clip` | `CLIP` | Text encoder |
| Required | `wildcard_text` | `STRING` | Text |
| Required | `populated_text` | `STRING` | Text |
| Required | `mode` | `COMBO` | `populate` / `fixed` / `reproduce` |
| Required | `Select to add LoRA` | `COMBO` | Dropdown |
| Required | `Select to add Wildcard` | `COMBO` | Dropdown |
| Required | `seed` | `INT` | Integer |
| Output 1 | `model` | `MODEL` | Diffusion model |
| Output 2 | `clip` | `CLIP` | Text encoder |
| Output 3 | `conditioning` | `CONDITIONING` | Conditioning |
| Output 4 | `populated_text` | `STRING` | Text |

<a name="node-93"></a>

### ImpactWildcardProcessor

Workflow ID `ImpactWildcardProcessor` · Menu `ImpactPack/Prompt`

![ImpactWildcardProcessor · wiring diagram](../docs-cn/art/node-093.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `wildcard_text` | `STRING` | Text |
| Required | `populated_text` | `STRING` | Text |
| Required | `mode` | `COMBO` | `populate` / `fixed` / `reproduce` |
| Required | `seed` | `INT` | Integer |
| Required | `Select to add Wildcard` | `COMBO` | Dropdown |
| Output 1 | `processed text` | `STRING` | Text |

<a name="node-94"></a>

### CombineRegionalPrompts

Workflow ID `CombineRegionalPrompts` · Menu `ImpactPack/Regional`

![CombineRegionalPrompts · wiring diagram](../docs-cn/art/node-094.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `regional_prompts1` | `REGIONAL_PROMPTS` | — |
| Output 1 | `REGIONAL_PROMPTS` | `REGIONAL_PROMPTS` | — |

<a name="node-95"></a>

### RegionalPrompt

Workflow ID `RegionalPrompt` · Menu `ImpactPack/Regional`

![RegionalPrompt · wiring diagram](../docs-cn/art/node-095.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `mask` | `MASK` | Mask |
| Required | `advanced_sampler` | `KSAMPLER_ADVANCED` | — |
| Optional | `variation_seed` | `INT` | Integer |
| Optional | `variation_strength` | `FLOAT` | 0.0 to 1.0 |
| Optional | `variation_method` | `COMBO` | Dropdown |
| Output 1 | `REGIONAL_PROMPTS` | `REGIONAL_PROMPTS` | — |

<a name="node-96"></a>

### RegionalSampler

Workflow ID `RegionalSampler` · Menu `ImpactPack/Regional`

![RegionalSampler · wiring diagram](../docs-cn/art/node-096.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `seed` | `INT` | Integer |
| Required | `seed_2nd` | `INT` | Integer |
| Required | `seed_2nd_mode` | `COMBO` | Dropdown |
| Required | `steps` | `INT` | 1 to 10000 |
| Required | `base_only_steps` | `INT` | 0 to 10000 |
| Required | `denoise` | `FLOAT` | 0.0 to 1.0 |
| Required | `samples` | `LATENT` | Latent samples |
| Required | `base_sampler` | `KSAMPLER_ADVANCED` | — |
| Required | `regional_prompts` | `REGIONAL_PROMPTS` | — |
| Required | `overlap_factor` | `INT` | 0 to 10000 |
| Required | `restore_latent` | `BOOLEAN` | Boolean |
| Required | `additional_mode` | `COMBO` | Dropdown |
| Required | `additional_sampler` | `COMBO` | Dropdown |
| Required | `additional_sigma_ratio` | `FLOAT` | 0.0 to 1.0 |
| Output 1 | `LATENT` | `LATENT` | Latent samples |

<a name="node-97"></a>

### RegionalSamplerAdvanced

Workflow ID `RegionalSamplerAdvanced` · Menu `ImpactPack/Regional`

![RegionalSamplerAdvanced · wiring diagram](../docs-cn/art/node-097.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `add_noise` | `BOOLEAN` | Boolean |
| Required | `noise_seed` | `INT` | Integer |
| Required | `steps` | `INT` | 1 to 10000 |
| Required | `start_at_step` | `INT` | 0 to 10000 |
| Required | `end_at_step` | `INT` | 0 to 10000 |
| Required | `overlap_factor` | `INT` | 0 to 10000 |
| Required | `restore_latent` | `BOOLEAN` | Boolean |
| Required | `return_with_leftover_noise` | `BOOLEAN` | Boolean |
| Required | `latent_image` | `LATENT` | Latent samples |
| Required | `base_sampler` | `KSAMPLER_ADVANCED` | — |
| Required | `regional_prompts` | `REGIONAL_PROMPTS` | — |
| Required | `additional_mode` | `COMBO` | Dropdown |
| Required | `additional_sampler` | `COMBO` | Dropdown |
| Required | `additional_sigma_ratio` | `FLOAT` | 0.0 to 1.0 |
| Output 1 | `LATENT` | `LATENT` | Latent samples |

<a name="node-98"></a>

### KSamplerAdvancedProvider

Workflow ID `KSamplerAdvancedProvider` · Menu `ImpactPack/Sampler`

![KSamplerAdvancedProvider · wiring diagram](../docs-cn/art/node-098.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `cfg` | `FLOAT` | 0.0 to 100.0 |
| Required | `sampler_name` | `COMBO` | Dropdown |
| Required | `scheduler` | `COMBO` | Dropdown |
| Required | `sigma_factor` | `FLOAT` | 0.0 to 10.0 |
| Required | `basic_pipe` | `BASIC_PIPE` | — |
| Optional | `sampler_opt` | `SAMPLER` | Sampler |
| Optional | `scheduler_func_opt` | `SCHEDULER_FUNC` | — |
| Output 1 | `KSAMPLER_ADVANCED` | `KSAMPLER_ADVANCED` | — |

<a name="node-99"></a>

### KSamplerProvider

Workflow ID `KSamplerProvider` · Menu `ImpactPack/Sampler`

![KSamplerProvider · wiring diagram](../docs-cn/art/node-099.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `seed` | `INT` | Integer |
| Required | `steps` | `INT` | 1 to 10000 |
| Required | `cfg` | `FLOAT` | 0.0 to 100.0 |
| Required | `sampler_name` | `COMBO` | Dropdown |
| Required | `scheduler` | `COMBO` | Dropdown |
| Required | `denoise` | `FLOAT` | 0.0 to 1.0 |
| Required | `basic_pipe` | `BASIC_PIPE` | — |
| Optional | `scheduler_func_opt` | `SCHEDULER_FUNC` | — |
| Output 1 | `KSAMPLER` | `KSAMPLER` | — |

<a name="node-100"></a>

### TiledKSamplerProvider

Workflow ID `TiledKSamplerProvider` · Menu `ImpactPack/Sampler`

![TiledKSamplerProvider · wiring diagram](../docs-cn/art/node-100.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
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
| Output 1 | `KSAMPLER` | `KSAMPLER` | — |

[Node index](nodes.md) · [Previous](ports-09.md) · [Next](ports-11.md)
