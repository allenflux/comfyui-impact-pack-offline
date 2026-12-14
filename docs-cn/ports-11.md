# ComfyUI-Impact-Pack · 接线图册

[返回节点索引](../README.md#catalog)　·　[上一页](ports-10.md)　·　[下一页](ports-12.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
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

工作流标识 `TwoAdvancedSamplersForMask`　·　菜单 `ImpactPack/Sampler`

```mermaid
flowchart LR
    N["TwoAdvancedSamplersForMask"]
    A["seed · INT<br/>steps · INT<br/>denoise · FLOAT<br/>samples · LATENT<br/>另有 4 项"] -->|必填| N
    N -->|输出| Z["LATENT"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `seed` | `INT` | 整数 |
| 必填 | `steps` | `INT` | 1 ～ 10000 |
| 必填 | `denoise` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `samples` | `LATENT` | 潜空间样本 |
| 必填 | `base_sampler` | `KSAMPLER_ADVANCED` | — |
| 必填 | `mask_sampler` | `KSAMPLER_ADVANCED` | — |
| 必填 | `mask` | `MASK` | 遮罩 |
| 必填 | `overlap_factor` | `INT` | 0 ～ 10000 |
| 输出 1 | `LATENT` | `LATENT` | 潜空间样本 |

<a name="node-102"></a>

### TwoSamplersForMask

工作流标识 `TwoSamplersForMask`　·　菜单 `ImpactPack/Sampler`

```mermaid
flowchart LR
    N["TwoSamplersForMask"]
    A["latent_image · LATENT<br/>base_sampler · KSAMPLER<br/>mask_sampler · KSAMPLER<br/>mask · MASK"] -->|必填| N
    N -->|输出| Z["LATENT"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `latent_image` | `LATENT` | 潜空间样本 |
| 必填 | `base_sampler` | `KSAMPLER` | — |
| 必填 | `mask_sampler` | `KSAMPLER` | — |
| 必填 | `mask` | `MASK` | 遮罩 |
| 输出 1 | `LATENT` | `LATENT` | 潜空间样本 |

<a name="node-103"></a>

### FaceDetailer

工作流标识 `FaceDetailer`　·　菜单 `ImpactPack/Simple`

```mermaid
flowchart LR
    N["FaceDetailer"]
    A["image · IMAGE<br/>model · MODEL<br/>clip · CLIP<br/>vae · VAE<br/>另有 27 项"] -->|必填| N
    B["sam_model_opt · SAM_MODEL<br/>segm_detector_opt · SEGM_DETECTOR<br/>detailer_hook · DETAILER_HOOK<br/>inpaint_model · BOOLEAN<br/>另有 4 项"] -->|可选| N
    N -->|输出| Z["image · IMAGE<br/>cropped_refined · IMAGE<br/>cropped_enhanced_alpha · IMAGE<br/>mask · MASK<br/>另有 2 项"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `model` | `MODEL` | 扩散模型 |
| 必填 | `clip` | `CLIP` | 文本编码器 |
| 必填 | `vae` | `VAE` | 图像编解码器 |
| 必填 | `guide_size` | `FLOAT` | 64 ～ 16384 |
| 必填 | `guide_size_for` | `BOOLEAN` | 布尔值 |
| 必填 | `max_size` | `FLOAT` | 64 ～ 16384 |
| 必填 | `seed` | `INT` | 整数 |
| 必填 | `steps` | `INT` | 1 ～ 10000 |
| 必填 | `cfg` | `FLOAT` | 0.0 ～ 100.0 |
| 必填 | `sampler_name` | `COMBO` | 下拉选项 |
| 必填 | `scheduler` | `COMBO` | 下拉选项 |
| 必填 | `positive` | `CONDITIONING` | 条件数据 |
| 必填 | `negative` | `CONDITIONING` | 条件数据 |
| 必填 | `denoise` | `FLOAT` | 0.0001 ～ 1.0 |
| 必填 | `feather` | `INT` | 0 ～ 100 |
| 必填 | `noise_mask` | `BOOLEAN` | 布尔值 |
| 必填 | `force_inpaint` | `BOOLEAN` | 布尔值 |
| 必填 | `bbox_threshold` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `bbox_dilation` | `INT` | -512 ～ 512 |
| 必填 | `bbox_crop_factor` | `FLOAT` | 1.0 ～ 10 |
| 必填 | `sam_detection_hint` | `COMBO` | 下拉选项 |
| 必填 | `sam_dilation` | `INT` | -512 ～ 512 |
| 必填 | `sam_threshold` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `sam_bbox_expansion` | `INT` | 0 ～ 1000 |
| 必填 | `sam_mask_hint_threshold` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `sam_mask_hint_use_negative` | `COMBO` | 下拉选项 |
| 必填 | `drop_size` | `INT` | 1 ～ 16384 |
| 必填 | `bbox_detector` | `BBOX_DETECTOR` | — |
| 必填 | `wildcard` | `STRING` | 文本 |
| 必填 | `cycle` | `INT` | 1 ～ 10 |
| 可选 | `sam_model_opt` | `SAM_MODEL` | — |
| 可选 | `segm_detector_opt` | `SEGM_DETECTOR` | — |
| 可选 | `detailer_hook` | `DETAILER_HOOK` | — |
| 可选 | `inpaint_model` | `BOOLEAN` | 布尔值 |
| 可选 | `noise_mask_feather` | `INT` | 0 ～ 100 |
| 可选 | `scheduler_func_opt` | `SCHEDULER_FUNC` | — |
| 可选 | `tiled_encode` | `BOOLEAN` | 布尔值 |
| 可选 | `tiled_decode` | `BOOLEAN` | 布尔值 |
| 输出 1 | `image` | `IMAGE` | 图像批次 |
| 输出 2 | `cropped_refined` | `IMAGE` | 列表 |
| 输出 3 | `cropped_enhanced_alpha` | `IMAGE` | 列表 |
| 输出 4 | `mask` | `MASK` | 遮罩 |
| 输出 5 | `detailer_pipe` | `DETAILER_PIPE` | — |
| 输出 6 | `cnet_images` | `IMAGE` | 列表 |

<a name="node-104"></a>

### FaceDetailer (pipe)

工作流标识 `FaceDetailerPipe`　·　菜单 `ImpactPack/Simple`

```mermaid
flowchart LR
    N["FaceDetailer (pipe)"]
    A["image · IMAGE<br/>detailer_pipe · DETAILER_PIPE<br/>guide_size · FLOAT<br/>guide_size_for · BOOLEAN<br/>另有 22 项"] -->|必填| N
    B["inpaint_model · BOOLEAN<br/>noise_mask_feather · INT<br/>scheduler_func_opt · SCHEDULER_FUNC<br/>tiled_encode · BOOLEAN<br/>另有 1 项"] -->|可选| N
    N -->|输出| Z["image · IMAGE<br/>cropped_refined · IMAGE<br/>cropped_enhanced_alpha · IMAGE<br/>mask · MASK<br/>另有 2 项"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `detailer_pipe` | `DETAILER_PIPE` | — |
| 必填 | `guide_size` | `FLOAT` | 64 ～ 16384 |
| 必填 | `guide_size_for` | `BOOLEAN` | 布尔值 |
| 必填 | `max_size` | `FLOAT` | 64 ～ 16384 |
| 必填 | `seed` | `INT` | 整数 |
| 必填 | `steps` | `INT` | 1 ～ 10000 |
| 必填 | `cfg` | `FLOAT` | 0.0 ～ 100.0 |
| 必填 | `sampler_name` | `COMBO` | 下拉选项 |
| 必填 | `scheduler` | `COMBO` | 下拉选项 |
| 必填 | `denoise` | `FLOAT` | 0.0001 ～ 1.0 |
| 必填 | `feather` | `INT` | 0 ～ 100 |
| 必填 | `noise_mask` | `BOOLEAN` | 布尔值 |
| 必填 | `force_inpaint` | `BOOLEAN` | 布尔值 |
| 必填 | `bbox_threshold` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `bbox_dilation` | `INT` | -512 ～ 512 |
| 必填 | `bbox_crop_factor` | `FLOAT` | 1.0 ～ 10 |
| 必填 | `sam_detection_hint` | `COMBO` | 下拉选项 |
| 必填 | `sam_dilation` | `INT` | -512 ～ 512 |
| 必填 | `sam_threshold` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `sam_bbox_expansion` | `INT` | 0 ～ 1000 |
| 必填 | `sam_mask_hint_threshold` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `sam_mask_hint_use_negative` | `COMBO` | 下拉选项 |
| 必填 | `drop_size` | `INT` | 1 ～ 16384 |
| 必填 | `refiner_ratio` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `cycle` | `INT` | 1 ～ 10 |
| 可选 | `inpaint_model` | `BOOLEAN` | 布尔值 |
| 可选 | `noise_mask_feather` | `INT` | 0 ～ 100 |
| 可选 | `scheduler_func_opt` | `SCHEDULER_FUNC` | — |
| 可选 | `tiled_encode` | `BOOLEAN` | 布尔值 |
| 可选 | `tiled_decode` | `BOOLEAN` | 布尔值 |
| 输出 1 | `image` | `IMAGE` | 图像批次 |
| 输出 2 | `cropped_refined` | `IMAGE` | 列表 |
| 输出 3 | `cropped_enhanced_alpha` | `IMAGE` | 列表 |
| 输出 4 | `mask` | `MASK` | 遮罩 |
| 输出 5 | `detailer_pipe` | `DETAILER_PIPE` | — |
| 输出 6 | `cnet_images` | `IMAGE` | 列表 |

<a name="node-105"></a>

### CfgScheduleHookProvider

工作流标识 `CfgScheduleHookProvider`　·　菜单 `ImpactPack/Upscale`

```mermaid
flowchart LR
    N["CfgScheduleHookProvider"]
    A["schedule_for_iteration · COMBO<br/>target_cfg · FLOAT"] -->|必填| N
    N -->|输出| Z["PK_HOOK"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `schedule_for_iteration` | `COMBO` | 下拉选项 |
| 必填 | `target_cfg` | `FLOAT` | 0.0 ～ 100.0 |
| 输出 1 | `PK_HOOK` | `PK_HOOK` | — |

<a name="node-106"></a>

### DenoiseScheduleHookProvider

工作流标识 `DenoiseScheduleHookProvider`　·　菜单 `ImpactPack/Upscale`

```mermaid
flowchart LR
    N["DenoiseScheduleHookProvider"]
    A["schedule_for_iteration · COMBO<br/>target_denoise · FLOAT"] -->|必填| N
    N -->|输出| Z["PK_HOOK"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `schedule_for_iteration` | `COMBO` | 下拉选项 |
| 必填 | `target_denoise` | `FLOAT` | 0.0 ～ 1.0 |
| 输出 1 | `PK_HOOK` | `PK_HOOK` | — |

<a name="node-107"></a>

### DetailerHookCombine

工作流标识 `DetailerHookCombine`　·　菜单 `ImpactPack/Upscale`

```mermaid
flowchart LR
    N["DetailerHookCombine"]
    A["hook1 · DETAILER_HOOK<br/>hook2 · DETAILER_HOOK"] -->|必填| N
    N -->|输出| Z["DETAILER_HOOK"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `hook1` | `DETAILER_HOOK` | — |
| 必填 | `hook2` | `DETAILER_HOOK` | — |
| 输出 1 | `DETAILER_HOOK` | `DETAILER_HOOK` | — |

<a name="node-108"></a>

### Iterative Upscale (Image)

工作流标识 `IterativeImageUpscale`　·　菜单 `ImpactPack/Upscale`

```mermaid
flowchart LR
    N["Iterative Upscale (Image)"]
    A["pixels · IMAGE<br/>upscale_factor · FLOAT<br/>steps · INT<br/>temp_prefix · STRING<br/>另有 4 项"] -->|必填| N
    N -->|输出| Z["image · IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `pixels` | `IMAGE` | 图像批次 |
| 必填 | `upscale_factor` | `FLOAT` | 1 ～ 10000 |
| 必填 | `steps` | `INT` | 1 ～ 10000 |
| 必填 | `temp_prefix` | `STRING` | 文本 |
| 必填 | `upscaler` | `UPSCALER` | — |
| 必填 | `vae` | `VAE` | 图像编解码器 |
| 必填 | `step_mode` | `COMBO` | 下拉选项 |
| 必填 | `vae_compression` | `INT` | 0 ～ 256 |
| 输出 1 | `image` | `IMAGE` | 图像批次 |

<a name="node-109"></a>

### Iterative Upscale (Latent/on Pixel Space)

工作流标识 `IterativeLatentUpscale`　·　菜单 `ImpactPack/Upscale`

```mermaid
flowchart LR
    N["Iterative Upscale (Latent/on Pixel Space)"]
    A["samples · LATENT<br/>upscale_factor · FLOAT<br/>steps · INT<br/>temp_prefix · STRING<br/>另有 3 项"] -->|必填| N
    N -->|输出| Z["latent · LATENT<br/>vae · VAE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `samples` | `LATENT` | 潜空间样本 |
| 必填 | `upscale_factor` | `FLOAT` | 1 ～ 10000 |
| 必填 | `steps` | `INT` | 1 ～ 10000 |
| 必填 | `temp_prefix` | `STRING` | 文本 |
| 必填 | `upscaler` | `UPSCALER` | — |
| 必填 | `step_mode` | `COMBO` | 下拉选项 |
| 必填 | `vae_compression` | `INT` | 0 ～ 256 |
| 输出 1 | `latent` | `LATENT` | 潜空间样本 |
| 输出 2 | `vae` | `VAE` | 图像编解码器 |

<a name="node-110"></a>

### Latent Scale (on Pixel Space)

工作流标识 `LatentPixelScale`　·　菜单 `ImpactPack/Upscale`

```mermaid
flowchart LR
    N["Latent Scale (on Pixel Space)"]
    A["samples · LATENT<br/>scale_method · COMBO<br/>scale_factor · FLOAT<br/>vae · VAE<br/>另有 1 项"] -->|必填| N
    B["upscale_model_opt · UPSCALE_MODEL"] -->|可选| N
    N -->|输出| Z["LATENT<br/>IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `samples` | `LATENT` | 潜空间样本 |
| 必填 | `scale_method` | `COMBO` | 下拉选项 |
| 必填 | `scale_factor` | `FLOAT` | 0.1 ～ 10000 |
| 必填 | `vae` | `VAE` | 图像编解码器 |
| 必填 | `use_tiled_vae` | `BOOLEAN` | 布尔值 |
| 可选 | `upscale_model_opt` | `UPSCALE_MODEL` | — |
| 输出 1 | `LATENT` | `LATENT` | 潜空间样本 |
| 输出 2 | `IMAGE` | `IMAGE` | 图像批次 |

[返回节点索引](../README.md#catalog)　·　[上一页](ports-10.md)　·　[下一页](ports-12.md)
