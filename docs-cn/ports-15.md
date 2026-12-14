# ComfyUI-Impact-Pack · 接线图册

[返回节点索引](../README.md#catalog)　·　[上一页](ports-14.md)　·　[下一页](ports-16.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [Gaussian Blur Mask](#node-141) | `ImpactGaussianBlurMask` | 3 / 0 | `MASK` |
| [Gaussian Blur Mask (SEGS)](#node-142) | `ImpactGaussianBlurMaskInSEGS` | 3 / 0 | `SEGS` |
| [Image Batch to Image List](#node-143) | `ImpactImageBatchToImageList` | 1 / 0 | `IMAGE` |
| [Image Receiver](#node-144) | `ImageReceiver` | 5 / 0 | `IMAGE` · `MASK` |
| [Image Sender](#node-145) | `ImageSender` | 3 / 0 | `IMAGE` |
| [Impact Scheduler Adapter](#node-146) | `ImpactSchedulerAdapter` | 2 / 0 | `COMBO` |
| [ImpactControlNetClearSEGS](#node-147) | `ImpactControlNetClearSEGS` | 1 / 0 | `SEGS` |
| [Inversed Switch (Any)](#node-148) | `ImpactInversedSwitch` | 2 / 1 | `*` |
| [IPAdapterApply (SEGS)](#node-149) | `ImpactIPAdapterApplySEGS` | 12 / 2 | `SEGS` |
| [LamaRemoverDetailerHookProvider](#node-150) | `LamaRemoverDetailerHookProvider` | 3 / 0 | `DETAILER_HOOK` |

<a name="node-141"></a>

### Gaussian Blur Mask

工作流标识 `ImpactGaussianBlurMask`　·　菜单 `ImpactPack/Util`

```mermaid
flowchart LR
    N["Gaussian Blur Mask"]
    A["mask · MASK<br/>kernel_size · INT<br/>sigma · FLOAT"] -->|必填| N
    N -->|输出| Z["MASK"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `mask` | `MASK` | 遮罩 |
| 必填 | `kernel_size` | `INT` | 0 ～ 100 |
| 必填 | `sigma` | `FLOAT` | 0.1 ～ 100.0 |
| 输出 1 | `MASK` | `MASK` | 遮罩 |

<a name="node-142"></a>

### Gaussian Blur Mask (SEGS)

工作流标识 `ImpactGaussianBlurMaskInSEGS`　·　菜单 `ImpactPack/Util`

```mermaid
flowchart LR
    N["Gaussian Blur Mask (SEGS)"]
    A["segs · SEGS<br/>kernel_size · INT<br/>sigma · FLOAT"] -->|必填| N
    N -->|输出| Z["SEGS"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `segs` | `SEGS` | — |
| 必填 | `kernel_size` | `INT` | 0 ～ 100 |
| 必填 | `sigma` | `FLOAT` | 0.1 ～ 100.0 |
| 输出 1 | `SEGS` | `SEGS` | — |

<a name="node-143"></a>

### Image Batch to Image List

工作流标识 `ImpactImageBatchToImageList`　·　菜单 `ImpactPack/Util`

```mermaid
flowchart LR
    N["Image Batch to Image List"]
    A["image · IMAGE"] -->|必填| N
    N -->|输出| Z["IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 输出 1 | `IMAGE` | `IMAGE` | 列表 |

<a name="node-144"></a>

### Image Receiver

工作流标识 `ImageReceiver`　·　菜单 `ImpactPack/Util`

```mermaid
flowchart LR
    N["Image Receiver"]
    A["image · COMBO<br/>link_id · INT<br/>save_to_workflow · BOOLEAN<br/>image_data · STRING<br/>另有 1 项"] -->|必填| N
    N -->|输出| Z["IMAGE<br/>MASK"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `COMBO` | 下拉选项 |
| 必填 | `link_id` | `INT` | 整数 |
| 必填 | `save_to_workflow` | `BOOLEAN` | 布尔值 |
| 必填 | `image_data` | `STRING` | 文本 |
| 必填 | `trigger_always` | `BOOLEAN` | 布尔值 |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |
| 输出 2 | `MASK` | `MASK` | 遮罩 |

<a name="node-145"></a>

### Image Sender

工作流标识 `ImageSender`　·　菜单 `ImpactPack/Util`

```mermaid
flowchart LR
    N["Image Sender"]
    A["images · IMAGE<br/>filename_prefix · STRING<br/>link_id · INT"] -->|必填| N
    N -->|输出| Z["images · IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `images` | `IMAGE` | 图像批次 |
| 必填 | `filename_prefix` | `STRING` | 文本 |
| 必填 | `link_id` | `INT` | 整数 |
| 输出 1 | `images` | `IMAGE` | 图像批次 |

可作为工作流执行终点。

<a name="node-146"></a>

### Impact Scheduler Adapter

工作流标识 `ImpactSchedulerAdapter`　·　菜单 `ImpactPack/Util`

```mermaid
flowchart LR
    N["Impact Scheduler Adapter"]
    A["scheduler · COMBO<br/>extra_scheduler · COMBO"] -->|必填| N
    N -->|输出| Z["scheduler · COMBO"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `scheduler` | `COMBO` | 下拉选项 |
| 必填 | `extra_scheduler` | `COMBO` | 下拉选项 |
| 输出 1 | `scheduler` | `COMBO` | 下拉选项 |

<a name="node-147"></a>

### ImpactControlNetClearSEGS

工作流标识 `ImpactControlNetClearSEGS`　·　菜单 `ImpactPack/Util`

```mermaid
flowchart LR
    N["ImpactControlNetClearSEGS"]
    A["segs · SEGS"] -->|必填| N
    N -->|输出| Z["SEGS"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `segs` | `SEGS` | — |
| 输出 1 | `SEGS` | `SEGS` | — |

<a name="node-148"></a>

### Inversed Switch (Any)

工作流标识 `ImpactInversedSwitch`　·　菜单 `ImpactPack/Util`

```mermaid
flowchart LR
    N["Inversed Switch (Any)"]
    A["select · INT<br/>input · *"] -->|必填| N
    B["sel_mode · BOOLEAN"] -->|可选| N
    N -->|输出| Z["*"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `select` | `INT` | 1 ～ 999999 |
| 必填 | `input` | `*` | 通配类型 |
| 可选 | `sel_mode` | `BOOLEAN` | 布尔值 |
| 输出 1 | `*` | `*` | 通配类型 |

<a name="node-149"></a>

### IPAdapterApply (SEGS)

工作流标识 `ImpactIPAdapterApplySEGS`　·　菜单 `ImpactPack/Util`

```mermaid
flowchart LR
    N["IPAdapterApply (SEGS)"]
    A["segs · SEGS<br/>ipadapter_pipe · IPADAPTER_PIPE<br/>weight · FLOAT<br/>noise · FLOAT<br/>另有 8 项"] -->|必填| N
    B["combine_embeds · COMBO<br/>neg_image · IMAGE"] -->|可选| N
    N -->|输出| Z["SEGS"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `segs` | `SEGS` | — |
| 必填 | `ipadapter_pipe` | `IPADAPTER_PIPE` | — |
| 必填 | `weight` | `FLOAT` | -1 ～ 3 |
| 必填 | `noise` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `weight_type` | `COMBO` | 下拉选项 |
| 必填 | `start_at` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `end_at` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `unfold_batch` | `BOOLEAN` | 布尔值 |
| 必填 | `faceid_v2` | `BOOLEAN` | 布尔值 |
| 必填 | `weight_v2` | `FLOAT` | -1 ～ 3 |
| 必填 | `context_crop_factor` | `FLOAT` | 1.0 ～ 100 |
| 必填 | `reference_image` | `IMAGE` | 图像批次 |
| 可选 | `combine_embeds` | `COMBO` | 下拉选项 |
| 可选 | `neg_image` | `IMAGE` | 图像批次 |
| 输出 1 | `SEGS` | `SEGS` | — |

<a name="node-150"></a>

### LamaRemoverDetailerHookProvider

工作流标识 `LamaRemoverDetailerHookProvider`　·　菜单 `ImpactPack/Util`

```mermaid
flowchart LR
    N["LamaRemoverDetailerHookProvider"]
    A["mask_threshold · INT<br/>gaussblur_radius · INT<br/>skip_sampling · BOOLEAN"] -->|必填| N
    N -->|输出| Z["DETAILER_HOOK"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `mask_threshold` | `INT` | 0 ～ 255 |
| 必填 | `gaussblur_radius` | `INT` | 0 ～ 20 |
| 必填 | `skip_sampling` | `BOOLEAN` | 布尔值 |
| 输出 1 | `DETAILER_HOOK` | `DETAILER_HOOK` | — |

[返回节点索引](../README.md#catalog)　·　[上一页](ports-14.md)　·　[下一页](ports-16.md)
