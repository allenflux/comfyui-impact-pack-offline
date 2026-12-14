# ComfyUI-Impact-Pack · 接线图册

[返回节点索引](../README.md#catalog)　·　[上一页](ports-12.md)　·　[下一页](ports-14.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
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

工作流标识 `SEGSUpscaler`　·　菜单 `ImpactPack/Upscale`

```mermaid
flowchart LR
    N["Upscaler (SEGS)"]
    A["image · IMAGE<br/>segs · SEGS<br/>model · MODEL<br/>clip · CLIP<br/>另有 16 项"] -->|必填| N
    B["upscale_model_opt · UPSCALE_MODEL<br/>upscaler_hook_opt · UPSCALER_HOOK<br/>scheduler_func_opt · SCHEDULER_FUNC"] -->|可选| N
    N -->|输出| Z["IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `segs` | `SEGS` | — |
| 必填 | `model` | `MODEL` | 扩散模型 |
| 必填 | `clip` | `CLIP` | 文本编码器 |
| 必填 | `vae` | `VAE` | 图像编解码器 |
| 必填 | `rescale_factor` | `FLOAT` | 0.01 ～ 100.0 |
| 必填 | `resampling_method` | `COMBO` | 下拉选项 |
| 必填 | `supersample` | `COMBO` | 下拉选项 |
| 必填 | `rounding_modulus` | `INT` | 8 ～ 1024 |
| 必填 | `seed` | `INT` | 整数 |
| 必填 | `steps` | `INT` | 1 ～ 10000 |
| 必填 | `cfg` | `FLOAT` | 0.0 ～ 100.0 |
| 必填 | `sampler_name` | `COMBO` | 下拉选项 |
| 必填 | `scheduler` | `COMBO` | 下拉选项 |
| 必填 | `positive` | `CONDITIONING` | 条件数据 |
| 必填 | `negative` | `CONDITIONING` | 条件数据 |
| 必填 | `denoise` | `FLOAT` | 0.0001 ～ 1.0 |
| 必填 | `feather` | `INT` | 0 ～ 100 |
| 必填 | `inpaint_model` | `BOOLEAN` | 布尔值 |
| 必填 | `noise_mask_feather` | `INT` | 0 ～ 100 |
| 可选 | `upscale_model_opt` | `UPSCALE_MODEL` | — |
| 可选 | `upscaler_hook_opt` | `UPSCALER_HOOK` | — |
| 可选 | `scheduler_func_opt` | `SCHEDULER_FUNC` | — |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |

<a name="node-122"></a>

### Upscaler (SEGS/pipe)

工作流标识 `SEGSUpscalerPipe`　·　菜单 `ImpactPack/Upscale`

```mermaid
flowchart LR
    N["Upscaler (SEGS/pipe)"]
    A["image · IMAGE<br/>segs · SEGS<br/>basic_pipe · BASIC_PIPE<br/>rescale_factor · FLOAT<br/>另有 12 项"] -->|必填| N
    B["upscale_model_opt · UPSCALE_MODEL<br/>upscaler_hook_opt · UPSCALER_HOOK<br/>scheduler_func_opt · SCHEDULER_FUNC"] -->|可选| N
    N -->|输出| Z["IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `segs` | `SEGS` | — |
| 必填 | `basic_pipe` | `BASIC_PIPE` | — |
| 必填 | `rescale_factor` | `FLOAT` | 0.01 ～ 100.0 |
| 必填 | `resampling_method` | `COMBO` | 下拉选项 |
| 必填 | `supersample` | `COMBO` | 下拉选项 |
| 必填 | `rounding_modulus` | `INT` | 8 ～ 1024 |
| 必填 | `seed` | `INT` | 整数 |
| 必填 | `steps` | `INT` | 1 ～ 10000 |
| 必填 | `cfg` | `FLOAT` | 0.0 ～ 100.0 |
| 必填 | `sampler_name` | `COMBO` | 下拉选项 |
| 必填 | `scheduler` | `COMBO` | 下拉选项 |
| 必填 | `denoise` | `FLOAT` | 0.0001 ～ 1.0 |
| 必填 | `feather` | `INT` | 0 ～ 100 |
| 必填 | `inpaint_model` | `BOOLEAN` | 布尔值 |
| 必填 | `noise_mask_feather` | `INT` | 0 ～ 100 |
| 可选 | `upscale_model_opt` | `UPSCALE_MODEL` | — |
| 可选 | `upscaler_hook_opt` | `UPSCALER_HOOK` | — |
| 可选 | `scheduler_func_opt` | `SCHEDULER_FUNC` | — |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |

<a name="node-123"></a>

### Assemble (SEGS)

工作流标识 `ImpactAssembleSEGS`　·　菜单 `ImpactPack/Util`

```mermaid
flowchart LR
    N["Assemble (SEGS)"]
    A["seg_header · SEGS_HEADER<br/>seg_elt · SEG_ELT"] -->|必填| N
    N -->|输出| Z["SEGS"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `seg_header` | `SEGS_HEADER` | — |
| 必填 | `seg_elt` | `SEG_ELT` | — |
| 输出 1 | `SEGS` | `SEGS` | — |

<a name="node-124"></a>

### BlackPatchRetryHookProvider

工作流标识 `BlackPatchRetryHookProvider`　·　菜单 `ImpactPack/Util`

```mermaid
flowchart LR
    N["BlackPatchRetryHookProvider"]
    A["mean_thresh · INT<br/>var_thresh · INT"] -->|必填| N
    N -->|输出| Z["DETAILER_HOOK"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `mean_thresh` | `INT` | 0 ～ 255 |
| 必填 | `var_thresh` | `INT` | 0 ～ 255 |
| 输出 1 | `DETAILER_HOOK` | `DETAILER_HOOK` | — |

<a name="node-125"></a>

### CLIPSegDetectorProvider

工作流标识 `CLIPSegDetectorProvider`　·　菜单 `ImpactPack/Util`

```mermaid
flowchart LR
    N["CLIPSegDetectorProvider"]
    A["text · STRING<br/>blur · FLOAT<br/>threshold · FLOAT<br/>dilation_factor · INT"] -->|必填| N
    N -->|输出| Z["BBOX_DETECTOR"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `text` | `STRING` | 文本 |
| 必填 | `blur` | `FLOAT` | 0 ～ 15 |
| 必填 | `threshold` | `FLOAT` | 0 ～ 1 |
| 必填 | `dilation_factor` | `INT` | 0 ～ 10 |
| 输出 1 | `BBOX_DETECTOR` | `BBOX_DETECTOR` | — |

<a name="node-126"></a>

### Combine Conditionings

工作流标识 `ImpactCombineConditionings`　·　菜单 `ImpactPack/Util`

```mermaid
flowchart LR
    N["Combine Conditionings"]
    A["conditioning1 · CONDITIONING"] -->|必填| N
    N -->|输出| Z["CONDITIONING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `conditioning1` | `CONDITIONING` | 条件数据 |
| 输出 1 | `CONDITIONING` | `CONDITIONING` | 条件数据 |

<a name="node-127"></a>

### Concat Conditionings

工作流标识 `ImpactConcatConditionings`　·　菜单 `ImpactPack/Util`

```mermaid
flowchart LR
    N["Concat Conditionings"]
    A["conditioning1 · CONDITIONING"] -->|必填| N
    N -->|输出| Z["CONDITIONING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `conditioning1` | `CONDITIONING` | 条件数据 |
| 输出 1 | `CONDITIONING` | `CONDITIONING` | 条件数据 |

<a name="node-128"></a>

### ControlNetApply (SEGS)

工作流标识 `ImpactControlNetApplyAdvancedSEGS`　·　菜单 `ImpactPack/Util`

```mermaid
flowchart LR
    N["ControlNetApply (SEGS)"]
    A["segs · SEGS<br/>control_net · CONTROL_NET<br/>strength · FLOAT<br/>start_percent · FLOAT<br/>另有 1 项"] -->|必填| N
    B["segs_preprocessor · SEGS_PREPROCESSOR<br/>control_image · IMAGE<br/>vae · VAE"] -->|可选| N
    N -->|输出| Z["SEGS"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `segs` | `SEGS` | — |
| 必填 | `control_net` | `CONTROL_NET` | 控制网络 |
| 必填 | `strength` | `FLOAT` | 0.0 ～ 10.0 |
| 必填 | `start_percent` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `end_percent` | `FLOAT` | 0.0 ～ 1.0 |
| 可选 | `segs_preprocessor` | `SEGS_PREPROCESSOR` | — |
| 可选 | `control_image` | `IMAGE` | 图像批次 |
| 可选 | `vae` | `VAE` | 图像编解码器 |
| 输出 1 | `SEGS` | `SEGS` | — |

<a name="node-129"></a>

### ControlNetApply (SEGS) - DEPRECATED

工作流标识 `ImpactControlNetApplySEGS`　·　菜单 `ImpactPack/Util`

```mermaid
flowchart LR
    N["ControlNetApply (SEGS) - DEPRECATED"]
    A["segs · SEGS<br/>control_net · CONTROL_NET<br/>strength · FLOAT"] -->|必填| N
    B["segs_preprocessor · SEGS_PREPROCESSOR<br/>control_image · IMAGE"] -->|可选| N
    N -->|输出| Z["SEGS"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `segs` | `SEGS` | — |
| 必填 | `control_net` | `CONTROL_NET` | 控制网络 |
| 必填 | `strength` | `FLOAT` | 0.0 ～ 10.0 |
| 可选 | `segs_preprocessor` | `SEGS_PREPROCESSOR` | — |
| 可选 | `control_image` | `IMAGE` | 图像批次 |
| 输出 1 | `SEGS` | `SEGS` | — |

<a name="node-130"></a>

### Count Elts in SEGS

工作流标识 `ImpactCount_Elts_in_SEGS`　·　菜单 `ImpactPack/Util`

```mermaid
flowchart LR
    N["Count Elts in SEGS"]
    A["segs · SEGS"] -->|必填| N
    N -->|输出| Z["INT"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `segs` | `SEGS` | — |
| 输出 1 | `INT` | `INT` | 整数 |

[返回节点索引](../README.md#catalog)　·　[上一页](ports-12.md)　·　[下一页](ports-14.md)
