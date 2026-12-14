# ComfyUI-Impact-Pack · 接线图册

[返回节点索引](../README.md#catalog)　·　[上一页](ports-11.md)　·　[下一页](ports-13.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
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

工作流标识 `NoiseInjectionHookProvider`　·　菜单 `ImpactPack/Upscale`

```mermaid
flowchart LR
    N["NoiseInjectionHookProvider"]
    A["schedule_for_iteration · COMBO<br/>source · COMBO<br/>seed · INT<br/>start_strength · FLOAT<br/>另有 1 项"] -->|必填| N
    N -->|输出| Z["PK_HOOK"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `schedule_for_iteration` | `COMBO` | 下拉选项 |
| 必填 | `source` | `COMBO` | 下拉选项 |
| 必填 | `seed` | `INT` | 整数 |
| 必填 | `start_strength` | `FLOAT` | 0.0 ～ 200.0 |
| 必填 | `end_strength` | `FLOAT` | 0.0 ～ 200.0 |
| 输出 1 | `PK_HOOK` | `PK_HOOK` | — |

<a name="node-112"></a>

### PixelKSampleHookCombine

工作流标识 `PixelKSampleHookCombine`　·　菜单 `ImpactPack/Upscale`

```mermaid
flowchart LR
    N["PixelKSampleHookCombine"]
    A["hook1 · PK_HOOK<br/>hook2 · PK_HOOK"] -->|必填| N
    N -->|输出| Z["PK_HOOK"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `hook1` | `PK_HOOK` | — |
| 必填 | `hook2` | `PK_HOOK` | — |
| 输出 1 | `PK_HOOK` | `PK_HOOK` | — |

<a name="node-113"></a>

### PixelKSampleUpscalerProvider

工作流标识 `PixelKSampleUpscalerProvider`　·　菜单 `ImpactPack/Upscale`

```mermaid
flowchart LR
    N["PixelKSampleUpscalerProvider"]
    A["scale_method · COMBO<br/>model · MODEL<br/>vae · VAE<br/>seed · INT<br/>另有 9 项"] -->|必填| N
    B["upscale_model_opt · UPSCALE_MODEL<br/>pk_hook_opt · PK_HOOK<br/>scheduler_func_opt · SCHEDULER_FUNC"] -->|可选| N
    N -->|输出| Z["UPSCALER"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `scale_method` | `COMBO` | 下拉选项 |
| 必填 | `model` | `MODEL` | 扩散模型 |
| 必填 | `vae` | `VAE` | 图像编解码器 |
| 必填 | `seed` | `INT` | 整数 |
| 必填 | `steps` | `INT` | 1 ～ 10000 |
| 必填 | `cfg` | `FLOAT` | 0.0 ～ 100.0 |
| 必填 | `sampler_name` | `COMBO` | 下拉选项 |
| 必填 | `scheduler` | `COMBO` | 下拉选项 |
| 必填 | `positive` | `CONDITIONING` | 条件数据 |
| 必填 | `negative` | `CONDITIONING` | 条件数据 |
| 必填 | `denoise` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `use_tiled_vae` | `BOOLEAN` | 布尔值 |
| 必填 | `tile_size` | `INT` | 320 ～ 4096 |
| 可选 | `upscale_model_opt` | `UPSCALE_MODEL` | — |
| 可选 | `pk_hook_opt` | `PK_HOOK` | — |
| 可选 | `scheduler_func_opt` | `SCHEDULER_FUNC` | — |
| 输出 1 | `UPSCALER` | `UPSCALER` | — |

<a name="node-114"></a>

### PixelKSampleUpscalerProviderPipe

工作流标识 `PixelKSampleUpscalerProviderPipe`　·　菜单 `ImpactPack/Upscale`

```mermaid
flowchart LR
    N["PixelKSampleUpscalerProviderPipe"]
    A["scale_method · COMBO<br/>seed · INT<br/>steps · INT<br/>cfg · FLOAT<br/>另有 6 项"] -->|必填| N
    B["upscale_model_opt · UPSCALE_MODEL<br/>pk_hook_opt · PK_HOOK<br/>scheduler_func_opt · SCHEDULER_FUNC<br/>tile_cnet_opt · CONTROL_NET<br/>另有 1 项"] -->|可选| N
    N -->|输出| Z["UPSCALER"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `scale_method` | `COMBO` | 下拉选项 |
| 必填 | `seed` | `INT` | 整数 |
| 必填 | `steps` | `INT` | 1 ～ 10000 |
| 必填 | `cfg` | `FLOAT` | 0.0 ～ 100.0 |
| 必填 | `sampler_name` | `COMBO` | 下拉选项 |
| 必填 | `scheduler` | `COMBO` | 下拉选项 |
| 必填 | `denoise` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `use_tiled_vae` | `BOOLEAN` | 布尔值 |
| 必填 | `basic_pipe` | `BASIC_PIPE` | — |
| 必填 | `tile_size` | `INT` | 320 ～ 4096 |
| 可选 | `upscale_model_opt` | `UPSCALE_MODEL` | — |
| 可选 | `pk_hook_opt` | `PK_HOOK` | — |
| 可选 | `scheduler_func_opt` | `SCHEDULER_FUNC` | — |
| 可选 | `tile_cnet_opt` | `CONTROL_NET` | 控制网络 |
| 可选 | `tile_cnet_strength` | `FLOAT` | 0.0 ～ 1.0 |
| 输出 1 | `UPSCALER` | `UPSCALER` | — |

<a name="node-115"></a>

### PixelTiledKSampleUpscalerProvider

工作流标识 `PixelTiledKSampleUpscalerProvider`　·　菜单 `ImpactPack/Upscale`

```mermaid
flowchart LR
    N["PixelTiledKSampleUpscalerProvider"]
    A["scale_method · COMBO<br/>model · MODEL<br/>vae · VAE<br/>seed · INT<br/>另有 10 项"] -->|必填| N
    B["upscale_model_opt · UPSCALE_MODEL<br/>pk_hook_opt · PK_HOOK<br/>tile_cnet_opt · CONTROL_NET<br/>tile_cnet_strength · FLOAT<br/>另有 1 项"] -->|可选| N
    N -->|输出| Z["UPSCALER"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `scale_method` | `COMBO` | 下拉选项 |
| 必填 | `model` | `MODEL` | 扩散模型 |
| 必填 | `vae` | `VAE` | 图像编解码器 |
| 必填 | `seed` | `INT` | 整数 |
| 必填 | `steps` | `INT` | 1 ～ 10000 |
| 必填 | `cfg` | `FLOAT` | 0.0 ～ 100.0 |
| 必填 | `sampler_name` | `COMBO` | 下拉选项 |
| 必填 | `scheduler` | `COMBO` | 下拉选项 |
| 必填 | `positive` | `CONDITIONING` | 条件数据 |
| 必填 | `negative` | `CONDITIONING` | 条件数据 |
| 必填 | `denoise` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `tile_width` | `INT` | 320 ～ 16384 |
| 必填 | `tile_height` | `INT` | 320 ～ 16384 |
| 必填 | `tiling_strategy` | `COMBO` | 下拉选项 |
| 可选 | `upscale_model_opt` | `UPSCALE_MODEL` | — |
| 可选 | `pk_hook_opt` | `PK_HOOK` | — |
| 可选 | `tile_cnet_opt` | `CONTROL_NET` | 控制网络 |
| 可选 | `tile_cnet_strength` | `FLOAT` | 0.0 ～ 1.0 |
| 可选 | `overlap` | `INT` | 0 ～ 4096 |
| 输出 1 | `UPSCALER` | `UPSCALER` | — |

<a name="node-116"></a>

### PixelTiledKSampleUpscalerProviderPipe

工作流标识 `PixelTiledKSampleUpscalerProviderPipe`　·　菜单 `ImpactPack/Upscale`

```mermaid
flowchart LR
    N["PixelTiledKSampleUpscalerProviderPipe"]
    A["scale_method · COMBO<br/>seed · INT<br/>steps · INT<br/>cfg · FLOAT<br/>另有 7 项"] -->|必填| N
    B["upscale_model_opt · UPSCALE_MODEL<br/>pk_hook_opt · PK_HOOK<br/>tile_cnet_opt · CONTROL_NET<br/>tile_cnet_strength · FLOAT"] -->|可选| N
    N -->|输出| Z["UPSCALER"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `scale_method` | `COMBO` | 下拉选项 |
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
| 可选 | `upscale_model_opt` | `UPSCALE_MODEL` | — |
| 可选 | `pk_hook_opt` | `PK_HOOK` | — |
| 可选 | `tile_cnet_opt` | `CONTROL_NET` | 控制网络 |
| 可选 | `tile_cnet_strength` | `FLOAT` | 0.0 ～ 1.0 |
| 输出 1 | `UPSCALER` | `UPSCALER` | — |

<a name="node-117"></a>

### StepsScheduleHookProvider

工作流标识 `StepsScheduleHookProvider`　·　菜单 `ImpactPack/Upscale`

```mermaid
flowchart LR
    N["StepsScheduleHookProvider"]
    A["schedule_for_iteration · COMBO<br/>target_steps · INT"] -->|必填| N
    N -->|输出| Z["PK_HOOK"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `schedule_for_iteration` | `COMBO` | 下拉选项 |
| 必填 | `target_steps` | `INT` | 1 ～ 10000 |
| 输出 1 | `PK_HOOK` | `PK_HOOK` | — |

<a name="node-118"></a>

### TwoSamplersForMask Upscaler Provider

工作流标识 `TwoSamplersForMaskUpscalerProvider`　·　菜单 `ImpactPack/Upscale`

```mermaid
flowchart LR
    N["TwoSamplersForMask Upscaler Provider"]
    A["scale_method · COMBO<br/>full_sample_schedule · COMBO<br/>use_tiled_vae · BOOLEAN<br/>base_sampler · KSAMPLER<br/>另有 4 项"] -->|必填| N
    B["full_sampler_opt · KSAMPLER<br/>upscale_model_opt · UPSCALE_MODEL<br/>pk_hook_base_opt · PK_HOOK<br/>pk_hook_mask_opt · PK_HOOK<br/>另有 1 项"] -->|可选| N
    N -->|输出| Z["UPSCALER"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `scale_method` | `COMBO` | 下拉选项 |
| 必填 | `full_sample_schedule` | `COMBO` | 下拉选项 |
| 必填 | `use_tiled_vae` | `BOOLEAN` | 布尔值 |
| 必填 | `base_sampler` | `KSAMPLER` | — |
| 必填 | `mask_sampler` | `KSAMPLER` | — |
| 必填 | `mask` | `MASK` | 遮罩 |
| 必填 | `vae` | `VAE` | 图像编解码器 |
| 必填 | `tile_size` | `INT` | 320 ～ 4096 |
| 可选 | `full_sampler_opt` | `KSAMPLER` | — |
| 可选 | `upscale_model_opt` | `UPSCALE_MODEL` | — |
| 可选 | `pk_hook_base_opt` | `PK_HOOK` | — |
| 可选 | `pk_hook_mask_opt` | `PK_HOOK` | — |
| 可选 | `pk_hook_full_opt` | `PK_HOOK` | — |
| 输出 1 | `UPSCALER` | `UPSCALER` | — |

<a name="node-119"></a>

### TwoSamplersForMask Upscaler Provider (pipe)

工作流标识 `TwoSamplersForMaskUpscalerProviderPipe`　·　菜单 `ImpactPack/Upscale`

```mermaid
flowchart LR
    N["TwoSamplersForMask Upscaler Provider (pipe)"]
    A["scale_method · COMBO<br/>full_sample_schedule · COMBO<br/>use_tiled_vae · BOOLEAN<br/>base_sampler · KSAMPLER<br/>另有 4 项"] -->|必填| N
    B["full_sampler_opt · KSAMPLER<br/>upscale_model_opt · UPSCALE_MODEL<br/>pk_hook_base_opt · PK_HOOK<br/>pk_hook_mask_opt · PK_HOOK<br/>另有 1 项"] -->|可选| N
    N -->|输出| Z["UPSCALER"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `scale_method` | `COMBO` | 下拉选项 |
| 必填 | `full_sample_schedule` | `COMBO` | 下拉选项 |
| 必填 | `use_tiled_vae` | `BOOLEAN` | 布尔值 |
| 必填 | `base_sampler` | `KSAMPLER` | — |
| 必填 | `mask_sampler` | `KSAMPLER` | — |
| 必填 | `mask` | `MASK` | 遮罩 |
| 必填 | `basic_pipe` | `BASIC_PIPE` | — |
| 必填 | `tile_size` | `INT` | 320 ～ 4096 |
| 可选 | `full_sampler_opt` | `KSAMPLER` | — |
| 可选 | `upscale_model_opt` | `UPSCALE_MODEL` | — |
| 可选 | `pk_hook_base_opt` | `PK_HOOK` | — |
| 可选 | `pk_hook_mask_opt` | `PK_HOOK` | — |
| 可选 | `pk_hook_full_opt` | `PK_HOOK` | — |
| 输出 1 | `UPSCALER` | `UPSCALER` | — |

<a name="node-120"></a>

### UnsamplerHookProvider

工作流标识 `UnsamplerHookProvider`　·　菜单 `ImpactPack/Upscale`

```mermaid
flowchart LR
    N["UnsamplerHookProvider"]
    A["model · MODEL<br/>steps · INT<br/>start_end_at_step · INT<br/>end_end_at_step · INT<br/>另有 7 项"] -->|必填| N
    N -->|输出| Z["PK_HOOK"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `model` | `MODEL` | 扩散模型 |
| 必填 | `steps` | `INT` | 1 ～ 10000 |
| 必填 | `start_end_at_step` | `INT` | 0 ～ 10000 |
| 必填 | `end_end_at_step` | `INT` | 0 ～ 10000 |
| 必填 | `cfg` | `FLOAT` | 0.0 ～ 100.0 |
| 必填 | `sampler_name` | `COMBO` | 下拉选项 |
| 必填 | `scheduler` | `COMBO` | 下拉选项 |
| 必填 | `normalize` | `COMBO` | 下拉选项 |
| 必填 | `positive` | `CONDITIONING` | 条件数据 |
| 必填 | `negative` | `CONDITIONING` | 条件数据 |
| 必填 | `schedule_for_iteration` | `COMBO` | 下拉选项 |
| 输出 1 | `PK_HOOK` | `PK_HOOK` | — |

[返回节点索引](../README.md#catalog)　·　[上一页](ports-11.md)　·　[下一页](ports-13.md)
