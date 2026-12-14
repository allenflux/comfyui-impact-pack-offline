# ComfyUI-Impact-Pack · 接线图册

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

```mermaid
flowchart LR
    N["ToDetailerPipeSDXL"]
    A["model · MODEL<br/>clip · CLIP<br/>vae · VAE<br/>positive · CONDITIONING<br/>另有 9 项"] -->|必填| N
    B["sam_model_opt · SAM_MODEL<br/>segm_detector_opt · SEGM_DETECTOR<br/>detailer_hook · DETAILER_HOOK"] -->|可选| N
    N -->|输出| Z["detailer_pipe · DETAILER_PIPE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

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

```mermaid
flowchart LR
    N["ImpactWildcardEncode"]
    A["model · MODEL<br/>clip · CLIP<br/>wildcard_text · STRING<br/>populated_text · STRING<br/>另有 4 项"] -->|必填| N
    N -->|输出| Z["model · MODEL<br/>clip · CLIP<br/>conditioning · CONDITIONING<br/>populated_text · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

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

```mermaid
flowchart LR
    N["ImpactWildcardProcessor"]
    A["wildcard_text · STRING<br/>populated_text · STRING<br/>mode · COMBO<br/>seed · INT<br/>另有 1 项"] -->|必填| N
    N -->|输出| Z["processed text · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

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

```mermaid
flowchart LR
    N["CombineRegionalPrompts"]
    A["regional_prompts1 · REGIONAL_PROMPTS"] -->|必填| N
    N -->|输出| Z["REGIONAL_PROMPTS"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `regional_prompts1` | `REGIONAL_PROMPTS` | — |
| 输出 1 | `REGIONAL_PROMPTS` | `REGIONAL_PROMPTS` | — |

<a name="node-95"></a>

### RegionalPrompt

工作流标识 `RegionalPrompt`　·　菜单 `ImpactPack/Regional`

```mermaid
flowchart LR
    N["RegionalPrompt"]
    A["mask · MASK<br/>advanced_sampler · KSAMPLER_ADVANCED"] -->|必填| N
    B["variation_seed · INT<br/>variation_strength · FLOAT<br/>variation_method · COMBO"] -->|可选| N
    N -->|输出| Z["REGIONAL_PROMPTS"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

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

```mermaid
flowchart LR
    N["RegionalSampler"]
    A["seed · INT<br/>seed_2nd · INT<br/>seed_2nd_mode · COMBO<br/>steps · INT<br/>另有 10 项"] -->|必填| N
    N -->|输出| Z["LATENT"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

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

```mermaid
flowchart LR
    N["RegionalSamplerAdvanced"]
    A["add_noise · BOOLEAN<br/>noise_seed · INT<br/>steps · INT<br/>start_at_step · INT<br/>另有 10 项"] -->|必填| N
    N -->|输出| Z["LATENT"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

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

```mermaid
flowchart LR
    N["KSamplerAdvancedProvider"]
    A["cfg · FLOAT<br/>sampler_name · COMBO<br/>scheduler · COMBO<br/>sigma_factor · FLOAT<br/>另有 1 项"] -->|必填| N
    B["sampler_opt · SAMPLER<br/>scheduler_func_opt · SCHEDULER_FUNC"] -->|可选| N
    N -->|输出| Z["KSAMPLER_ADVANCED"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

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

```mermaid
flowchart LR
    N["KSamplerProvider"]
    A["seed · INT<br/>steps · INT<br/>cfg · FLOAT<br/>sampler_name · COMBO<br/>另有 3 项"] -->|必填| N
    B["scheduler_func_opt · SCHEDULER_FUNC"] -->|可选| N
    N -->|输出| Z["KSAMPLER"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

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

```mermaid
flowchart LR
    N["TiledKSamplerProvider"]
    A["seed · INT<br/>steps · INT<br/>cfg · FLOAT<br/>sampler_name · COMBO<br/>另有 6 项"] -->|必填| N
    N -->|输出| Z["KSAMPLER"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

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
