# ComfyUI-Impact-Pack · 接线图册

[返回节点索引](../README.md#catalog)　·　[上一页](ports-01.md)　·　[下一页](ports-03.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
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

工作流标识 `DetailerForEachPipeForAnimateDiff`　·　菜单 `ImpactPack/Detailer`

```mermaid
flowchart LR
    N["Detailer For Video (SEGS/pipe)"]
    A["image_frames · IMAGE<br/>segs · SEGS<br/>guide_size · FLOAT<br/>guide_size_for · BOOLEAN<br/>另有 10 项"] -->|必填| N
    B["detailer_hook · DETAILER_HOOK<br/>refiner_basic_pipe_opt · BASIC_PIPE<br/>noise_mask_feather · INT<br/>scheduler_func_opt · SCHEDULER_FUNC"] -->|可选| N
    N -->|输出| Z["image · IMAGE<br/>segs · SEGS<br/>basic_pipe · BASIC_PIPE<br/>cnet_images · IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image_frames` | `IMAGE` | 图像批次 |
| 必填 | `segs` | `SEGS` | — |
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
| 必填 | `basic_pipe` | `BASIC_PIPE` | — |
| 必填 | `refiner_ratio` | `FLOAT` | 0.0 ～ 1.0 |
| 可选 | `detailer_hook` | `DETAILER_HOOK` | — |
| 可选 | `refiner_basic_pipe_opt` | `BASIC_PIPE` | — |
| 可选 | `noise_mask_feather` | `INT` | 0 ～ 100 |
| 可选 | `scheduler_func_opt` | `SCHEDULER_FUNC` | — |
| 输出 1 | `image` | `IMAGE` | 图像批次 |
| 输出 2 | `segs` | `SEGS` | — |
| 输出 3 | `basic_pipe` | `BASIC_PIPE` | — |
| 输出 4 | `cnet_images` | `IMAGE` | 列表 |

<a name="node-12"></a>

### DetailerDebug (SEGS)

工作流标识 `DetailerForEachDebug`　·　菜单 `ImpactPack/Detailer`

```mermaid
flowchart LR
    N["DetailerDebug (SEGS)"]
    A["image · IMAGE<br/>segs · SEGS<br/>model · MODEL<br/>clip · CLIP<br/>另有 17 项"] -->|必填| N
    B["detailer_hook · DETAILER_HOOK<br/>inpaint_model · BOOLEAN<br/>noise_mask_feather · INT<br/>scheduler_func_opt · SCHEDULER_FUNC<br/>另有 2 项"] -->|可选| N
    N -->|输出| Z["image · IMAGE<br/>cropped · IMAGE<br/>cropped_refined · IMAGE<br/>cropped_refined_alpha · IMAGE<br/>另有 1 项"]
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
| 必填 | `wildcard` | `STRING` | 文本 |
| 必填 | `cycle` | `INT` | 1 ～ 10 |
| 可选 | `detailer_hook` | `DETAILER_HOOK` | — |
| 可选 | `inpaint_model` | `BOOLEAN` | 布尔值 |
| 可选 | `noise_mask_feather` | `INT` | 0 ～ 100 |
| 可选 | `scheduler_func_opt` | `SCHEDULER_FUNC` | — |
| 可选 | `tiled_encode` | `BOOLEAN` | 布尔值 |
| 可选 | `tiled_decode` | `BOOLEAN` | 布尔值 |
| 输出 1 | `image` | `IMAGE` | 图像批次 |
| 输出 2 | `cropped` | `IMAGE` | 列表 |
| 输出 3 | `cropped_refined` | `IMAGE` | 列表 |
| 输出 4 | `cropped_refined_alpha` | `IMAGE` | 列表 |
| 输出 5 | `cnet_images` | `IMAGE` | 列表 |

<a name="node-13"></a>

### DetailerDebug (SEGS/pipe)

工作流标识 `DetailerForEachDebugPipe`　·　菜单 `ImpactPack/Detailer`

```mermaid
flowchart LR
    N["DetailerDebug (SEGS/pipe)"]
    A["image · IMAGE<br/>segs · SEGS<br/>guide_size · FLOAT<br/>guide_size_for · BOOLEAN<br/>另有 14 项"] -->|必填| N
    B["detailer_hook · DETAILER_HOOK<br/>refiner_basic_pipe_opt · BASIC_PIPE<br/>inpaint_model · BOOLEAN<br/>noise_mask_feather · INT<br/>另有 3 项"] -->|可选| N
    N -->|输出| Z["image · IMAGE<br/>segs · SEGS<br/>basic_pipe · BASIC_PIPE<br/>cropped · IMAGE<br/>另有 3 项"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `segs` | `SEGS` | — |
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
| 必填 | `basic_pipe` | `BASIC_PIPE` | — |
| 必填 | `wildcard` | `STRING` | 文本 |
| 必填 | `refiner_ratio` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `cycle` | `INT` | 1 ～ 10 |
| 可选 | `detailer_hook` | `DETAILER_HOOK` | — |
| 可选 | `refiner_basic_pipe_opt` | `BASIC_PIPE` | — |
| 可选 | `inpaint_model` | `BOOLEAN` | 布尔值 |
| 可选 | `noise_mask_feather` | `INT` | 0 ～ 100 |
| 可选 | `scheduler_func_opt` | `SCHEDULER_FUNC` | — |
| 可选 | `tiled_encode` | `BOOLEAN` | 布尔值 |
| 可选 | `tiled_decode` | `BOOLEAN` | 布尔值 |
| 输出 1 | `image` | `IMAGE` | 图像批次 |
| 输出 2 | `segs` | `SEGS` | — |
| 输出 3 | `basic_pipe` | `BASIC_PIPE` | — |
| 输出 4 | `cropped` | `IMAGE` | 列表 |
| 输出 5 | `cropped_refined` | `IMAGE` | 列表 |
| 输出 6 | `cropped_refined_alpha` | `IMAGE` | 列表 |
| 输出 7 | `cnet_images` | `IMAGE` | 列表 |

<a name="node-14"></a>

### MaskDetailer (pipe)

工作流标识 `MaskDetailerPipe`　·　菜单 `ImpactPack/Detailer`

```mermaid
flowchart LR
    N["MaskDetailer (pipe)"]
    A["image · IMAGE<br/>mask · MASK<br/>basic_pipe · BASIC_PIPE<br/>guide_size · FLOAT<br/>另有 15 项"] -->|必填| N
    B["refiner_basic_pipe_opt · BASIC_PIPE<br/>detailer_hook · DETAILER_HOOK<br/>inpaint_model · BOOLEAN<br/>noise_mask_feather · INT<br/>另有 3 项"] -->|可选| N
    N -->|输出| Z["image · IMAGE<br/>cropped_refined · IMAGE<br/>cropped_enhanced_alpha · IMAGE<br/>basic_pipe · BASIC_PIPE<br/>另有 1 项"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `mask` | `MASK` | 遮罩 |
| 必填 | `basic_pipe` | `BASIC_PIPE` | — |
| 必填 | `guide_size` | `FLOAT` | 64 ～ 16384 |
| 必填 | `guide_size_for` | `BOOLEAN` | 布尔值 |
| 必填 | `max_size` | `FLOAT` | 64 ～ 16384 |
| 必填 | `mask_mode` | `BOOLEAN` | 布尔值 |
| 必填 | `seed` | `INT` | 整数 |
| 必填 | `steps` | `INT` | 1 ～ 10000 |
| 必填 | `cfg` | `FLOAT` | 0.0 ～ 100.0 |
| 必填 | `sampler_name` | `COMBO` | 下拉选项 |
| 必填 | `scheduler` | `COMBO` | 下拉选项 |
| 必填 | `denoise` | `FLOAT` | 0.0001 ～ 1.0 |
| 必填 | `feather` | `INT` | 0 ～ 100 |
| 必填 | `crop_factor` | `FLOAT` | 1.0 ～ 10 |
| 必填 | `drop_size` | `INT` | 1 ～ 16384 |
| 必填 | `refiner_ratio` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `batch_size` | `INT` | 1 ～ 100 |
| 必填 | `cycle` | `INT` | 1 ～ 10 |
| 可选 | `refiner_basic_pipe_opt` | `BASIC_PIPE` | — |
| 可选 | `detailer_hook` | `DETAILER_HOOK` | — |
| 可选 | `inpaint_model` | `BOOLEAN` | 布尔值 |
| 可选 | `noise_mask_feather` | `INT` | 0 ～ 100 |
| 可选 | `bbox_fill` | `BOOLEAN` | 布尔值 |
| 可选 | `contour_fill` | `BOOLEAN` | 布尔值 |
| 可选 | `scheduler_func_opt` | `SCHEDULER_FUNC` | — |
| 输出 1 | `image` | `IMAGE` | 图像批次 |
| 输出 2 | `cropped_refined` | `IMAGE` | 列表 |
| 输出 3 | `cropped_enhanced_alpha` | `IMAGE` | 列表 |
| 输出 4 | `basic_pipe` | `BASIC_PIPE` | — |
| 输出 5 | `refiner_basic_pipe_opt` | `BASIC_PIPE` | — |

<a name="node-15"></a>

### NoiseInjectionDetailerHookProvider

工作流标识 `NoiseInjectionDetailerHookProvider`　·　菜单 `ImpactPack/Detailer`

```mermaid
flowchart LR
    N["NoiseInjectionDetailerHookProvider"]
    A["schedule_for_cycle · COMBO<br/>source · COMBO<br/>seed · INT<br/>start_strength · FLOAT<br/>另有 1 项"] -->|必填| N
    N -->|输出| Z["DETAILER_HOOK"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `schedule_for_cycle` | `COMBO` | 下拉选项 |
| 必填 | `source` | `COMBO` | 下拉选项 |
| 必填 | `seed` | `INT` | 整数 |
| 必填 | `start_strength` | `FLOAT` | 0.0 ～ 200.0 |
| 必填 | `end_strength` | `FLOAT` | 0.0 ～ 200.0 |
| 输出 1 | `DETAILER_HOOK` | `DETAILER_HOOK` | — |

<a name="node-16"></a>

### SEGSDetailer

工作流标识 `SEGSDetailer`　·　菜单 `ImpactPack/Detailer`

```mermaid
flowchart LR
    N["SEGSDetailer"]
    A["image · IMAGE<br/>segs · SEGS<br/>guide_size · FLOAT<br/>guide_size_for · BOOLEAN<br/>另有 13 项"] -->|必填| N
    B["refiner_basic_pipe_opt · BASIC_PIPE<br/>inpaint_model · BOOLEAN<br/>noise_mask_feather · INT<br/>scheduler_func_opt · SCHEDULER_FUNC"] -->|可选| N
    N -->|输出| Z["segs · SEGS<br/>cnet_images · IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `segs` | `SEGS` | — |
| 必填 | `guide_size` | `FLOAT` | 64 ～ 16384 |
| 必填 | `guide_size_for` | `BOOLEAN` | 布尔值 |
| 必填 | `max_size` | `FLOAT` | 64 ～ 16384 |
| 必填 | `seed` | `INT` | 整数 |
| 必填 | `steps` | `INT` | 1 ～ 10000 |
| 必填 | `cfg` | `FLOAT` | 0.0 ～ 100.0 |
| 必填 | `sampler_name` | `COMBO` | 下拉选项 |
| 必填 | `scheduler` | `COMBO` | 下拉选项 |
| 必填 | `denoise` | `FLOAT` | 0.0001 ～ 1.0 |
| 必填 | `noise_mask` | `BOOLEAN` | 布尔值 |
| 必填 | `force_inpaint` | `BOOLEAN` | 布尔值 |
| 必填 | `basic_pipe` | `BASIC_PIPE` | — |
| 必填 | `refiner_ratio` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `batch_size` | `INT` | 1 ～ 100 |
| 必填 | `cycle` | `INT` | 1 ～ 10 |
| 可选 | `refiner_basic_pipe_opt` | `BASIC_PIPE` | — |
| 可选 | `inpaint_model` | `BOOLEAN` | 布尔值 |
| 可选 | `noise_mask_feather` | `INT` | 0 ～ 100 |
| 可选 | `scheduler_func_opt` | `SCHEDULER_FUNC` | — |
| 输出 1 | `segs` | `SEGS` | — |
| 输出 2 | `cnet_images` | `IMAGE` | 列表 |

<a name="node-17"></a>

### SEGSDetailer For Video (SEGS/pipe)

工作流标识 `SEGSDetailerForAnimateDiff`　·　菜单 `ImpactPack/Detailer`

```mermaid
flowchart LR
    N["SEGSDetailer For Video (SEGS/pipe)"]
    A["image_frames · IMAGE<br/>segs · SEGS<br/>guide_size · FLOAT<br/>guide_size_for · BOOLEAN<br/>另有 9 项"] -->|必填| N
    B["refiner_basic_pipe_opt · BASIC_PIPE<br/>noise_mask_feather · INT<br/>scheduler_func_opt · SCHEDULER_FUNC"] -->|可选| N
    N -->|输出| Z["segs · SEGS<br/>cnet_images · IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image_frames` | `IMAGE` | 图像批次 |
| 必填 | `segs` | `SEGS` | — |
| 必填 | `guide_size` | `FLOAT` | 64 ～ 16384 |
| 必填 | `guide_size_for` | `BOOLEAN` | 布尔值 |
| 必填 | `max_size` | `FLOAT` | 64 ～ 16384 |
| 必填 | `seed` | `INT` | 整数 |
| 必填 | `steps` | `INT` | 1 ～ 10000 |
| 必填 | `cfg` | `FLOAT` | 0.0 ～ 100.0 |
| 必填 | `sampler_name` | `COMBO` | 下拉选项 |
| 必填 | `scheduler` | `COMBO` | 下拉选项 |
| 必填 | `denoise` | `FLOAT` | 0.0001 ～ 1.0 |
| 必填 | `basic_pipe` | `BASIC_PIPE` | — |
| 必填 | `refiner_ratio` | `FLOAT` | 0.0 ～ 1.0 |
| 可选 | `refiner_basic_pipe_opt` | `BASIC_PIPE` | — |
| 可选 | `noise_mask_feather` | `INT` | 0 ～ 100 |
| 可选 | `scheduler_func_opt` | `SCHEDULER_FUNC` | — |
| 输出 1 | `segs` | `SEGS` | — |
| 输出 2 | `cnet_images` | `IMAGE` | 列表 |

<a name="node-18"></a>

### SEGSPaste

工作流标识 `SEGSPaste`　·　菜单 `ImpactPack/Detailer`

```mermaid
flowchart LR
    N["SEGSPaste"]
    A["image · IMAGE<br/>segs · SEGS<br/>feather · INT<br/>alpha · INT"] -->|必填| N
    B["ref_image_opt · IMAGE"] -->|可选| N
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
| 必填 | `feather` | `INT` | 0 ～ 100 |
| 必填 | `alpha` | `INT` | 0 ～ 255 |
| 可选 | `ref_image_opt` | `IMAGE` | 图像批次 |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |

<a name="node-19"></a>

### UnsamplerDetailerHookProvider

工作流标识 `UnsamplerDetailerHookProvider`　·　菜单 `ImpactPack/Detailer`

```mermaid
flowchart LR
    N["UnsamplerDetailerHookProvider"]
    A["model · MODEL<br/>steps · INT<br/>start_end_at_step · INT<br/>end_end_at_step · INT<br/>另有 7 项"] -->|必填| N
    N -->|输出| Z["DETAILER_HOOK"]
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
| 必填 | `schedule_for_cycle` | `COMBO` | 下拉选项 |
| 输出 1 | `DETAILER_HOOK` | `DETAILER_HOOK` | — |

<a name="node-20"></a>

### VariationNoiseDetailerHookProvider

工作流标识 `VariationNoiseDetailerHookProvider`　·　菜单 `ImpactPack/Detailer`

```mermaid
flowchart LR
    N["VariationNoiseDetailerHookProvider"]
    A["seed · INT<br/>strength · FLOAT"] -->|必填| N
    N -->|输出| Z["DETAILER_HOOK"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `seed` | `INT` | 整数 |
| 必填 | `strength` | `FLOAT` | 0.0 ～ 1.0 |
| 输出 1 | `DETAILER_HOOK` | `DETAILER_HOOK` | — |

[返回节点索引](../README.md#catalog)　·　[上一页](ports-01.md)　·　[下一页](ports-03.md)
