# ComfyUI-Impact-Pack · 接线图册

[返回节点索引](../README.md#catalog)　·　[上一页](ports-16.md)　·　[下一页](ports-18.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [Preview Bridge (Latent)](#node-161) | `PreviewBridgeLatent` | 3 / 3 | `LATENT` · `MASK` |
| [PreviewDetailerHookProvider](#node-162) | `PreviewDetailerHookProvider` | 1 / 0 | `DETAILER_HOOK` · `UPSCALER_HOOK` |
| [Reencode Latent](#node-163) | `ReencodeLatent` | 5 / 1 | `LATENT` |
| [Reencode Latent (pipe)](#node-164) | `ReencodeLatentPipe` | 4 / 0 | `LATENT` |
| [Remove Image from SEGS](#node-165) | `RemoveImageFromSEGS` | 1 / 0 | `SEGS` |
| [Remove Noise Mask](#node-166) | `RemoveNoiseMask` | 1 / 0 | `LATENT` |
| [ScaleBy BBOX (SEG\_ELT)](#node-167) | `ImpactScaleBy_BBOX_SEG_ELT` | 2 / 0 | `SEG_ELT` |
| [SEGS Assign (label)](#node-168) | `ImpactSEGSLabelAssign` | 2 / 0 | `SEGS` |
| [SEGS Concat](#node-169) | `ImpactSEGSConcat` | 1 / 0 | `SEGS` |
| [SEGS Filter (intersection)](#node-170) | `ImpactSEGSIntersectionFilter` | 3 / 0 | `SEGS` |

<a name="node-161"></a>

### Preview Bridge (Latent)

工作流标识 `PreviewBridgeLatent`　·　菜单 `ImpactPack/Util`

```mermaid
flowchart LR
    N["Preview Bridge (Latent)"]
    A["latent · LATENT<br/>image · STRING<br/>preview_method · COMBO"] -->|必填| N
    B["vae_opt · VAE<br/>block · BOOLEAN<br/>restore_mask · COMBO"] -->|可选| N
    N -->|输出| Z["LATENT<br/>MASK"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `latent` | `LATENT` | 潜空间样本 |
| 必填 | `image` | `STRING` | 文本 |
| 必填 | `preview_method` | `COMBO` | 下拉选项 |
| 可选 | `vae_opt` | `VAE` | 图像编解码器 |
| 可选 | `block` | `BOOLEAN` | 布尔值 |
| 可选 | `restore_mask` | `COMBO` | 下拉选项 |
| 输出 1 | `LATENT` | `LATENT` | 潜空间样本 |
| 输出 2 | `MASK` | `MASK` | 遮罩 |

可作为工作流执行终点。

<a name="node-162"></a>

### PreviewDetailerHookProvider

工作流标识 `PreviewDetailerHookProvider`　·　菜单 `ImpactPack/Util`

```mermaid
flowchart LR
    N["PreviewDetailerHookProvider"]
    A["quality · INT"] -->|必填| N
    N -->|输出| Z["DETAILER_HOOK<br/>UPSCALER_HOOK"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `quality` | `INT` | 20 ～ 100 |
| 输出 1 | `DETAILER_HOOK` | `DETAILER_HOOK` | — |
| 输出 2 | `UPSCALER_HOOK` | `UPSCALER_HOOK` | — |

<a name="node-163"></a>

### Reencode Latent

工作流标识 `ReencodeLatent`　·　菜单 `ImpactPack/Util`

```mermaid
flowchart LR
    N["Reencode Latent"]
    A["samples · LATENT<br/>tile_mode · COMBO<br/>input_vae · VAE<br/>output_vae · VAE<br/>另有 1 项"] -->|必填| N
    B["overlap · INT"] -->|可选| N
    N -->|输出| Z["LATENT"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `samples` | `LATENT` | 潜空间样本 |
| 必填 | `tile_mode` | `COMBO` | 下拉选项 |
| 必填 | `input_vae` | `VAE` | 图像编解码器 |
| 必填 | `output_vae` | `VAE` | 图像编解码器 |
| 必填 | `tile_size` | `INT` | 320 ～ 4096 |
| 可选 | `overlap` | `INT` | 0 ～ 4096 |
| 输出 1 | `LATENT` | `LATENT` | 潜空间样本 |

<a name="node-164"></a>

### Reencode Latent (pipe)

工作流标识 `ReencodeLatentPipe`　·　菜单 `ImpactPack/Util`

```mermaid
flowchart LR
    N["Reencode Latent (pipe)"]
    A["samples · LATENT<br/>tile_mode · COMBO<br/>input_basic_pipe · BASIC_PIPE<br/>output_basic_pipe · BASIC_PIPE"] -->|必填| N
    N -->|输出| Z["LATENT"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `samples` | `LATENT` | 潜空间样本 |
| 必填 | `tile_mode` | `COMBO` | 下拉选项 |
| 必填 | `input_basic_pipe` | `BASIC_PIPE` | — |
| 必填 | `output_basic_pipe` | `BASIC_PIPE` | — |
| 输出 1 | `LATENT` | `LATENT` | 潜空间样本 |

<a name="node-165"></a>

### Remove Image from SEGS

工作流标识 `RemoveImageFromSEGS`　·　菜单 `ImpactPack/Util`

```mermaid
flowchart LR
    N["Remove Image from SEGS"]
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

<a name="node-166"></a>

### Remove Noise Mask

工作流标识 `RemoveNoiseMask`　·　菜单 `ImpactPack/Util`

```mermaid
flowchart LR
    N["Remove Noise Mask"]
    A["samples · LATENT"] -->|必填| N
    N -->|输出| Z["LATENT"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `samples` | `LATENT` | 潜空间样本 |
| 输出 1 | `LATENT` | `LATENT` | 潜空间样本 |

<a name="node-167"></a>

### ScaleBy BBOX (SEG\_ELT)

工作流标识 `ImpactScaleBy_BBOX_SEG_ELT`　·　菜单 `ImpactPack/Util`

```mermaid
flowchart LR
    N["ScaleBy BBOX (SEG_ELT)"]
    A["seg · SEG_ELT<br/>scale_by · FLOAT"] -->|必填| N
    N -->|输出| Z["SEG_ELT"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `seg` | `SEG_ELT` | — |
| 必填 | `scale_by` | `FLOAT` | 0.01 ～ 8.0 |
| 输出 1 | `SEG_ELT` | `SEG_ELT` | — |

<a name="node-168"></a>

### SEGS Assign (label)

工作流标识 `ImpactSEGSLabelAssign`　·　菜单 `ImpactPack/Util`

```mermaid
flowchart LR
    N["SEGS Assign (label)"]
    A["segs · SEGS<br/>labels · STRING"] -->|必填| N
    N -->|输出| Z["SEGS"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `segs` | `SEGS` | — |
| 必填 | `labels` | `STRING` | 文本 |
| 输出 1 | `SEGS` | `SEGS` | — |

<a name="node-169"></a>

### SEGS Concat

工作流标识 `ImpactSEGSConcat`　·　菜单 `ImpactPack/Util`

```mermaid
flowchart LR
    N["SEGS Concat"]
    A["segs1 · SEGS"] -->|必填| N
    N -->|输出| Z["SEGS"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `segs1` | `SEGS` | — |
| 输出 1 | `SEGS` | `SEGS` | — |

<a name="node-170"></a>

### SEGS Filter (intersection)

工作流标识 `ImpactSEGSIntersectionFilter`　·　菜单 `ImpactPack/Util`

```mermaid
flowchart LR
    N["SEGS Filter (intersection)"]
    A["segs1 · SEGS<br/>segs2 · SEGS<br/>ioa_threshold · FLOAT"] -->|必填| N
    N -->|输出| Z["filtered_SEGS · SEGS"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `segs1` | `SEGS` | — |
| 必填 | `segs2` | `SEGS` | — |
| 必填 | `ioa_threshold` | `FLOAT` | 0.0 ～ 1.0 |
| 输出 1 | `filtered_SEGS` | `SEGS` | — |

[返回节点索引](../README.md#catalog)　·　[上一页](ports-16.md)　·　[下一页](ports-18.md)
