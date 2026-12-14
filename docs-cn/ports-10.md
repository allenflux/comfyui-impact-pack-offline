# Impact Pack · 接线图册

[返回节点索引](../README.md#catalog)　·　[上一页](ports-09.md)　·　[下一页](ports-11.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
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

工作流标识 `ToDetailerPipeSDXL`　·　菜单 `ImpactPack/Pipe`

![ToDetailerPipeSDXL · 接线图](art/node-091.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `model` | `MODEL` | 扩散模型 |
| 必填 | `clip` | `CLIP` | 文本编码器 |
| 必填 | `vae` | `VAE` | 图像编解码器 |
| 必填 | `positive` | `CONDITIONING` | 条件数据 |
| 必填 | `negative` | `CONDITIONING` | 条件数据 |
| 必填 | `refiner_model` | `MODEL` | 扩散模型 |
| 必填 | `refiner_clip` | `CLIP` | 文本编码器 |
| 必填 | `refiner_positive` | `CONDITIONING` | 条件数据 |
| 必填 | `refiner_negative` | `CONDITIONING` | 条件数据 |
| 必填 | `bbox_detector` | `BBOX_DETECTOR` | — |
| 必填 | `wildcard` | `STRING` | 文本 |
| 必填 | `Select to add LoRA` | `COMBO` | 下拉选项 |
| 必填 | `Select to add Wildcard` | `COMBO` | 下拉选项 |
| 可选 | `sam_model_opt` | `SAM_MODEL` | — |
| 可选 | `segm_detector_opt` | `SEGM_DETECTOR` | — |
| 可选 | `detailer_hook` | `DETAILER_HOOK` | — |
| 输出 1 | `detailer_pipe` | `DETAILER_PIPE` | — |

<a name="node-92"></a>

### ImpactWildcardEncode

工作流标识 `ImpactWildcardEncode`　·　菜单 `ImpactPack/Prompt`

![ImpactWildcardEncode · 接线图](art/node-092.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `model` | `MODEL` | 扩散模型 |
| 必填 | `clip` | `CLIP` | 文本编码器 |
| 必填 | `wildcard_text` | `STRING` | 文本 |
| 必填 | `populated_text` | `STRING` | 文本 |
| 必填 | `mode` | `COMBO` | `populate` / `fixed` / `reproduce` |
| 必填 | `Select to add LoRA` | `COMBO` | 下拉选项 |
| 必填 | `Select to add Wildcard` | `COMBO` | 下拉选项 |
| 必填 | `seed` | `INT` | 整数 |
| 输出 1 | `model` | `MODEL` | 扩散模型 |
| 输出 2 | `clip` | `CLIP` | 文本编码器 |
| 输出 3 | `conditioning` | `CONDITIONING` | 条件数据 |
| 输出 4 | `populated_text` | `STRING` | 文本 |

<a name="node-93"></a>

### ImpactWildcardProcessor

工作流标识 `ImpactWildcardProcessor`　·　菜单 `ImpactPack/Prompt`

![ImpactWildcardProcessor · 接线图](art/node-093.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `wildcard_text` | `STRING` | 文本 |
| 必填 | `populated_text` | `STRING` | 文本 |
| 必填 | `mode` | `COMBO` | `populate` / `fixed` / `reproduce` |
| 必填 | `seed` | `INT` | 整数 |
| 必填 | `Select to add Wildcard` | `COMBO` | 下拉选项 |
| 输出 1 | `processed text` | `STRING` | 文本 |

<a name="node-94"></a>

### CombineRegionalPrompts

工作流标识 `CombineRegionalPrompts`　·　菜单 `ImpactPack/Regional`

![CombineRegionalPrompts · 接线图](art/node-094.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `regional_prompts1` | `REGIONAL_PROMPTS` | — |
| 输出 1 | `REGIONAL_PROMPTS` | `REGIONAL_PROMPTS` | — |

<a name="node-95"></a>

### RegionalPrompt

工作流标识 `RegionalPrompt`　·　菜单 `ImpactPack/Regional`

![RegionalPrompt · 接线图](art/node-095.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `mask` | `MASK` | 遮罩 |
| 必填 | `advanced_sampler` | `KSAMPLER_ADVANCED` | — |
| 可选 | `variation_seed` | `INT` | 整数 |
| 可选 | `variation_strength` | `FLOAT` | 0.0 ～ 1.0 |
| 可选 | `variation_method` | `COMBO` | 下拉选项 |
| 输出 1 | `REGIONAL_PROMPTS` | `REGIONAL_PROMPTS` | — |

<a name="node-96"></a>

### RegionalSampler

工作流标识 `RegionalSampler`　·　菜单 `ImpactPack/Regional`

![RegionalSampler · 接线图](art/node-096.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `seed` | `INT` | 整数 |
| 必填 | `seed_2nd` | `INT` | 整数 |
| 必填 | `seed_2nd_mode` | `COMBO` | 下拉选项 |
| 必填 | `steps` | `INT` | 1 ～ 10000 |
| 必填 | `base_only_steps` | `INT` | 0 ～ 10000 |
| 必填 | `denoise` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `samples` | `LATENT` | 潜空间样本 |
| 必填 | `base_sampler` | `KSAMPLER_ADVANCED` | — |
| 必填 | `regional_prompts` | `REGIONAL_PROMPTS` | — |
| 必填 | `overlap_factor` | `INT` | 0 ～ 10000 |
| 必填 | `restore_latent` | `BOOLEAN` | 布尔值 |
| 必填 | `additional_mode` | `COMBO` | 下拉选项 |
| 必填 | `additional_sampler` | `COMBO` | 下拉选项 |
| 必填 | `additional_sigma_ratio` | `FLOAT` | 0.0 ～ 1.0 |
| 输出 1 | `LATENT` | `LATENT` | 潜空间样本 |

<a name="node-97"></a>

### RegionalSamplerAdvanced

工作流标识 `RegionalSamplerAdvanced`　·　菜单 `ImpactPack/Regional`

![RegionalSamplerAdvanced · 接线图](art/node-097.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `add_noise` | `BOOLEAN` | 布尔值 |
| 必填 | `noise_seed` | `INT` | 整数 |
| 必填 | `steps` | `INT` | 1 ～ 10000 |
| 必填 | `start_at_step` | `INT` | 0 ～ 10000 |
| 必填 | `end_at_step` | `INT` | 0 ～ 10000 |
| 必填 | `overlap_factor` | `INT` | 0 ～ 10000 |
| 必填 | `restore_latent` | `BOOLEAN` | 布尔值 |
| 必填 | `return_with_leftover_noise` | `BOOLEAN` | 布尔值 |
| 必填 | `latent_image` | `LATENT` | 潜空间样本 |
| 必填 | `base_sampler` | `KSAMPLER_ADVANCED` | — |
| 必填 | `regional_prompts` | `REGIONAL_PROMPTS` | — |
| 必填 | `additional_mode` | `COMBO` | 下拉选项 |
| 必填 | `additional_sampler` | `COMBO` | 下拉选项 |
| 必填 | `additional_sigma_ratio` | `FLOAT` | 0.0 ～ 1.0 |
| 输出 1 | `LATENT` | `LATENT` | 潜空间样本 |

<a name="node-98"></a>

### KSamplerAdvancedProvider

工作流标识 `KSamplerAdvancedProvider`　·　菜单 `ImpactPack/Sampler`

![KSamplerAdvancedProvider · 接线图](art/node-098.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `cfg` | `FLOAT` | 0.0 ～ 100.0 |
| 必填 | `sampler_name` | `COMBO` | 下拉选项 |
| 必填 | `scheduler` | `COMBO` | 下拉选项 |
| 必填 | `sigma_factor` | `FLOAT` | 0.0 ～ 10.0 |
| 必填 | `basic_pipe` | `BASIC_PIPE` | — |
| 可选 | `sampler_opt` | `SAMPLER` | 采样器 |
| 可选 | `scheduler_func_opt` | `SCHEDULER_FUNC` | — |
| 输出 1 | `KSAMPLER_ADVANCED` | `KSAMPLER_ADVANCED` | — |

<a name="node-99"></a>

### KSamplerProvider

工作流标识 `KSamplerProvider`　·　菜单 `ImpactPack/Sampler`

![KSamplerProvider · 接线图](art/node-099.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `seed` | `INT` | 整数 |
| 必填 | `steps` | `INT` | 1 ～ 10000 |
| 必填 | `cfg` | `FLOAT` | 0.0 ～ 100.0 |
| 必填 | `sampler_name` | `COMBO` | 下拉选项 |
| 必填 | `scheduler` | `COMBO` | 下拉选项 |
| 必填 | `denoise` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `basic_pipe` | `BASIC_PIPE` | — |
| 可选 | `scheduler_func_opt` | `SCHEDULER_FUNC` | — |
| 输出 1 | `KSAMPLER` | `KSAMPLER` | — |

<a name="node-100"></a>

### TiledKSamplerProvider

工作流标识 `TiledKSamplerProvider`　·　菜单 `ImpactPack/Sampler`

![TiledKSamplerProvider · 接线图](art/node-100.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `seed` | `INT` | 整数 |
| 必填 | `steps` | `INT` | 1 ～ 10000 |
| 必填 | `cfg` | `FLOAT` | 0.0 ～ 100.0 |
| 必填 | `sampler_name` | `COMBO` | 下拉选项 |
| 必填 | `scheduler` | `COMBO` | 下拉选项 |
| 必填 | `denoise` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `tile_width` | `INT` | 320 ～ 16384 |
| 必填 | `tile_height` | `INT` | 320 ～ 16384 |
| 必填 | `tiling_strategy` | `COMBO` | 下拉选项 |
| 必填 | `basic_pipe` | `BASIC_PIPE` | — |
| 输出 1 | `KSAMPLER` | `KSAMPLER` | — |

[返回节点索引](../README.md#catalog)　·　[上一页](ports-09.md)　·　[下一页](ports-11.md)
