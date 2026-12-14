# Impact Pack · 接线图册

[返回节点索引](../README.md#catalog)　·　[上一页](ports-19.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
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

工作流标识 `SEGSSwitch`　·　菜单 `ImpactPack/Util`

![Switch (SEGS/legacy) · 接线图](art/node-191.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `select` | `INT` | 1 ～ 999999 |
| 必填 | `sel_mode` | `BOOLEAN` | 布尔值 |
| 可选 | `input1` | `*` | 通配类型 |
| 输出 1 | `selected_value` | `*` | 通配类型 |
| 输出 2 | `selected_label` | `STRING` | 文本 |
| 输出 3 | `selected_index` | `INT` | 整数 |

<a name="node-192"></a>

### Wildcard Prompt from String

工作流标识 `WildcardPromptFromString`　·　菜单 `ImpactPack/Util`

![Wildcard Prompt from String · 接线图](art/node-192.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `string` | `STRING` | 接线输入 |
| 必填 | `delimiter` | `STRING` | 文本 |
| 必填 | `prefix_all` | `STRING` | 文本 |
| 必填 | `postfix_all` | `STRING` | 文本 |
| 必填 | `restrict_to_tags` | `STRING` | 文本 |
| 必填 | `exclude_tags` | `STRING` | 文本 |
| 输出 1 | `wildcard` | `STRING` | 文本 |
| 输出 2 | `segs_labels` | `STRING` | 文本 |

<a name="node-193"></a>

### Make Tile SEGS

工作流标识 `ImpactMakeTileSEGS`　·　菜单 `ImpactPack/__for_testing`

![Make Tile SEGS · 接线图](art/node-193.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `images` | `IMAGE` | 图像批次 |
| 必填 | `bbox_size` | `INT` | 64 ～ 4096 |
| 必填 | `crop_factor` | `FLOAT` | 1.0 ～ 10 |
| 必填 | `min_overlap` | `INT` | 0 ～ 512 |
| 必填 | `filter_segs_dilation` | `INT` | -255 ～ 255 |
| 必填 | `mask_irregularity` | `FLOAT` | 0 ～ 1.0 |
| 必填 | `irregular_mask_mode` | `COMBO` | 下拉选项 |
| 可选 | `filter_in_segs_opt` | `SEGS` | — |
| 可选 | `filter_out_segs_opt` | `SEGS` | — |
| 输出 1 | `SEGS` | `SEGS` | — |

<a name="node-194"></a>

### GITSScheduler Func Provider

工作流标识 `GITSSchedulerFuncProvider`　·　菜单 `ImpactPack/sampling`

![GITSScheduler Func Provider · 接线图](art/node-194.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `coeff` | `FLOAT` | 0.8 ～ 1.5 |
| 必填 | `denoise` | `FLOAT` | 0.0 ～ 1.0 |
| 输出 1 | `SCHEDULER_FUNC` | `SCHEDULER_FUNC` | — |

<a name="node-195"></a>

### KSampler (Advanced/pipe)

工作流标识 `ImpactKSamplerAdvancedBasicPipe`　·　菜单 `ImpactPack/sampling`

![KSampler (Advanced/pipe) · 接线图](art/node-195.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `basic_pipe` | `BASIC_PIPE` | — |
| 必填 | `add_noise` | `BOOLEAN` | 布尔值 |
| 必填 | `noise_seed` | `INT` | 整数 |
| 必填 | `steps` | `INT` | 1 ～ 10000 |
| 必填 | `cfg` | `FLOAT` | 0.0 ～ 100.0 |
| 必填 | `sampler_name` | `COMBO` | 下拉选项 |
| 必填 | `scheduler` | `COMBO` | 下拉选项 |
| 必填 | `latent_image` | `LATENT` | 潜空间样本 |
| 必填 | `start_at_step` | `INT` | 0 ～ 10000 |
| 必填 | `end_at_step` | `INT` | 0 ～ 10000 |
| 必填 | `return_with_leftover_noise` | `BOOLEAN` | 布尔值 |
| 可选 | `scheduler_func_opt` | `SCHEDULER_FUNC` | — |
| 输出 1 | `BASIC_PIPE` | `BASIC_PIPE` | — |
| 输出 2 | `LATENT` | `LATENT` | 潜空间样本 |
| 输出 3 | `VAE` | `VAE` | 图像编解码器 |

<a name="node-196"></a>

### KSampler (pipe)

工作流标识 `ImpactKSamplerBasicPipe`　·　菜单 `ImpactPack/sampling`

![KSampler (pipe) · 接线图](art/node-196.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `basic_pipe` | `BASIC_PIPE` | — |
| 必填 | `seed` | `INT` | 整数 |
| 必填 | `steps` | `INT` | 1 ～ 10000 |
| 必填 | `cfg` | `FLOAT` | 0.0 ～ 100.0 |
| 必填 | `sampler_name` | `COMBO` | 下拉选项 |
| 必填 | `scheduler` | `COMBO` | 下拉选项 |
| 必填 | `latent_image` | `LATENT` | 潜空间样本 |
| 必填 | `denoise` | `FLOAT` | 0.0 ～ 1.0 |
| 可选 | `scheduler_func_opt` | `SCHEDULER_FUNC` | — |
| 输出 1 | `BASIC_PIPE` | `BASIC_PIPE` | — |
| 输出 2 | `LATENT` | `LATENT` | 潜空间样本 |
| 输出 3 | `VAE` | `VAE` | 图像编解码器 |

<a name="node-197"></a>

### Negative Cond Placeholder

工作流标识 `ImpactNegativeConditioningPlaceholder`　·　菜单 `ImpactPack/sampling`

![Negative Cond Placeholder · 接线图](art/node-197.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 输出 1 | `CONDITIONING` | `CONDITIONING` | 条件数据 |

[返回节点索引](../README.md#catalog)　·　[上一页](ports-19.md)
