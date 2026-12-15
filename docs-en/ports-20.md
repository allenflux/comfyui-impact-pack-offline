# Impact Pack · Node reference

[Node index](nodes.md) · [Previous](ports-19.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [Switch (SEGS/legacy)](#node-191) | `SEGSSwitch` | 2 / 1 | `*` · `STRING` · `INT` |
| [Wildcard Prompt from String](#node-192) | `WildcardPromptFromString` | 6 / 0 | `STRING` |
| [Make Tile SEGS](#node-193) | `ImpactMakeTileSEGS` | 7 / 2 | `SEGS` |
| [GITSScheduler Func Provider](#node-194) | `GITSSchedulerFuncProvider` | 2 / 0 | `SCHEDULER_FUNC` |
| [KSampler (Advanced/pipe)](#node-195) | `ImpactKSamplerAdvancedBasicPipe` | 11 / 1 | `BASIC_PIPE` · `LATENT` · `VAE` |
| [KSampler (pipe)](#node-196) | `ImpactKSamplerBasicPipe` | 8 / 1 | `BASIC_PIPE` · `LATENT` · `VAE` |
| [Negative Cond Placeholder](#node-197) | `ImpactNegativeConditioningPlaceholder` | 0 / 0 | `CONDITIONING` |

<a name="node-191"></a>

### Switch (SEGS/legacy)

Workflow ID `SEGSSwitch` · Menu `ImpactPack/Util`

![Switch (SEGS/legacy) · wiring diagram](../docs-cn/art/node-191.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `select` | `INT` | 1 to 999999 |
| Required | `sel_mode` | `BOOLEAN` | Boolean |
| Optional | `input1` | `*` | Wildcard |
| Output 1 | `selected_value` | `*` | Wildcard |
| Output 2 | `selected_label` | `STRING` | Text |
| Output 3 | `selected_index` | `INT` | Integer |

<a name="node-192"></a>

### Wildcard Prompt from String

Workflow ID `WildcardPromptFromString` · Menu `ImpactPack/Util`

![Wildcard Prompt from String · wiring diagram](../docs-cn/art/node-192.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `string` | `STRING` | Connected input |
| Required | `delimiter` | `STRING` | Text |
| Required | `prefix_all` | `STRING` | Text |
| Required | `postfix_all` | `STRING` | Text |
| Required | `restrict_to_tags` | `STRING` | Text |
| Required | `exclude_tags` | `STRING` | Text |
| Output 1 | `wildcard` | `STRING` | Text |
| Output 2 | `segs_labels` | `STRING` | Text |

<a name="node-193"></a>

### Make Tile SEGS

Workflow ID `ImpactMakeTileSEGS` · Menu `ImpactPack/__for_testing`

![Make Tile SEGS · wiring diagram](../docs-cn/art/node-193.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `images` | `IMAGE` | Image batch |
| Required | `bbox_size` | `INT` | 64 to 4096 |
| Required | `crop_factor` | `FLOAT` | 1.0 to 10 |
| Required | `min_overlap` | `INT` | 0 to 512 |
| Required | `filter_segs_dilation` | `INT` | -255 to 255 |
| Required | `mask_irregularity` | `FLOAT` | 0 to 1.0 |
| Required | `irregular_mask_mode` | `COMBO` | Dropdown |
| Optional | `filter_in_segs_opt` | `SEGS` | — |
| Optional | `filter_out_segs_opt` | `SEGS` | — |
| Output 1 | `SEGS` | `SEGS` | — |

<a name="node-194"></a>

### GITSScheduler Func Provider

Workflow ID `GITSSchedulerFuncProvider` · Menu `ImpactPack/sampling`

![GITSScheduler Func Provider · wiring diagram](../docs-cn/art/node-194.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `coeff` | `FLOAT` | 0.8 to 1.5 |
| Required | `denoise` | `FLOAT` | 0.0 to 1.0 |
| Output 1 | `SCHEDULER_FUNC` | `SCHEDULER_FUNC` | — |

<a name="node-195"></a>

### KSampler (Advanced/pipe)

Workflow ID `ImpactKSamplerAdvancedBasicPipe` · Menu `ImpactPack/sampling`

![KSampler (Advanced/pipe) · wiring diagram](../docs-cn/art/node-195.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `basic_pipe` | `BASIC_PIPE` | — |
| Required | `add_noise` | `BOOLEAN` | Boolean |
| Required | `noise_seed` | `INT` | Integer |
| Required | `steps` | `INT` | 1 to 10000 |
| Required | `cfg` | `FLOAT` | 0.0 to 100.0 |
| Required | `sampler_name` | `COMBO` | Dropdown |
| Required | `scheduler` | `COMBO` | Dropdown |
| Required | `latent_image` | `LATENT` | Latent samples |
| Required | `start_at_step` | `INT` | 0 to 10000 |
| Required | `end_at_step` | `INT` | 0 to 10000 |
| Required | `return_with_leftover_noise` | `BOOLEAN` | Boolean |
| Optional | `scheduler_func_opt` | `SCHEDULER_FUNC` | — |
| Output 1 | `BASIC_PIPE` | `BASIC_PIPE` | — |
| Output 2 | `LATENT` | `LATENT` | Latent samples |
| Output 3 | `VAE` | `VAE` | VAE |

<a name="node-196"></a>

### KSampler (pipe)

Workflow ID `ImpactKSamplerBasicPipe` · Menu `ImpactPack/sampling`

![KSampler (pipe) · wiring diagram](../docs-cn/art/node-196.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `basic_pipe` | `BASIC_PIPE` | — |
| Required | `seed` | `INT` | Integer |
| Required | `steps` | `INT` | 1 to 10000 |
| Required | `cfg` | `FLOAT` | 0.0 to 100.0 |
| Required | `sampler_name` | `COMBO` | Dropdown |
| Required | `scheduler` | `COMBO` | Dropdown |
| Required | `latent_image` | `LATENT` | Latent samples |
| Required | `denoise` | `FLOAT` | 0.0 to 1.0 |
| Optional | `scheduler_func_opt` | `SCHEDULER_FUNC` | — |
| Output 1 | `BASIC_PIPE` | `BASIC_PIPE` | — |
| Output 2 | `LATENT` | `LATENT` | Latent samples |
| Output 3 | `VAE` | `VAE` | VAE |

<a name="node-197"></a>

### Negative Cond Placeholder

Workflow ID `ImpactNegativeConditioningPlaceholder` · Menu `ImpactPack/sampling`

![Negative Cond Placeholder · wiring diagram](../docs-cn/art/node-197.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Output 1 | `CONDITIONING` | `CONDITIONING` | Conditioning |

[Node index](nodes.md) · [Previous](ports-19.md)
