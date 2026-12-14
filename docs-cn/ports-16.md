# ComfyUI-Impact-Pack · 接线图册

[返回节点索引](../README.md#catalog)　·　[上一页](ports-15.md)　·　[下一页](ports-17.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [LatentReceiver](#node-151) | `LatentReceiver` | 3 / 0 | `LATENT` |
| [LatentSender](#node-152) | `LatentSender` | 4 / 0 | 执行终点 |
| [List Bridge](#node-153) | `ImpactListBridge` | 1 / 0 | `*` |
| [Make Image Batch](#node-154) | `ImpactMakeImageBatch` | 0 / 1 | `IMAGE` |
| [Make Image List](#node-155) | `ImpactMakeImageList` | 0 / 1 | `IMAGE` |
| [Make List (Any)](#node-156) | `ImpactMakeAnyList` | 0 / 1 | `*` |
| [Make Mask Batch](#node-157) | `ImpactMakeMaskBatch` | 0 / 1 | `MASK` |
| [Make Mask List](#node-158) | `ImpactMakeMaskList` | 1 / 0 | `MASK` |
| [Picker (SEGS)](#node-159) | `ImpactSEGSPicker` | 2 / 1 | `SEGS` |
| [Preview Bridge (Image)](#node-160) | `PreviewBridge` | 2 / 2 | `IMAGE` · `MASK` |

<a name="node-151"></a>

### LatentReceiver

工作流标识 `LatentReceiver`　·　菜单 `ImpactPack/Util`

```mermaid
flowchart LR
    N["LatentReceiver"]
    A["latent · COMBO<br/>link_id · INT<br/>trigger_always · BOOLEAN"] -->|必填| N
    N -->|输出| Z["LATENT"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `latent` | `COMBO` | 下拉选项 |
| 必填 | `link_id` | `INT` | 整数 |
| 必填 | `trigger_always` | `BOOLEAN` | 布尔值 |
| 输出 1 | `LATENT` | `LATENT` | 潜空间样本 |

<a name="node-152"></a>

### LatentSender

工作流标识 `LatentSender`　·　菜单 `ImpactPack/Util`

```mermaid
flowchart LR
    N["LatentSender"]
    A["samples · LATENT<br/>filename_prefix · STRING<br/>link_id · INT<br/>preview_method · COMBO"] -->|必填| N
    N --> Z["执行终点"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `samples` | `LATENT` | 潜空间样本 |
| 必填 | `filename_prefix` | `STRING` | 文本 |
| 必填 | `link_id` | `INT` | 整数 |
| 必填 | `preview_method` | `COMBO` | 下拉选项 |

可作为工作流执行终点。

<a name="node-153"></a>

### List Bridge

工作流标识 `ImpactListBridge`　·　菜单 `ImpactPack/Util`

```mermaid
flowchart LR
    N["List Bridge"]
    A["list_input · *"] -->|必填| N
    N -->|输出| Z["list_output · *"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `list_input` | `*` | 通配类型 |
| 输出 1 | `list_output` | `*` | 列表 |

<a name="node-154"></a>

### Make Image Batch

工作流标识 `ImpactMakeImageBatch`　·　菜单 `ImpactPack/Util`

```mermaid
flowchart LR
    N["Make Image Batch"]
    B["image1 · IMAGE"] -->|可选| N
    N -->|输出| Z["IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 可选 | `image1` | `IMAGE` | 图像批次 |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |

<a name="node-155"></a>

### Make Image List

工作流标识 `ImpactMakeImageList`　·　菜单 `ImpactPack/Util`

```mermaid
flowchart LR
    N["Make Image List"]
    B["image1 · IMAGE"] -->|可选| N
    N -->|输出| Z["IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 可选 | `image1` | `IMAGE` | 图像批次 |
| 输出 1 | `IMAGE` | `IMAGE` | 列表 |

<a name="node-156"></a>

### Make List (Any)

工作流标识 `ImpactMakeAnyList`　·　菜单 `ImpactPack/Util`

```mermaid
flowchart LR
    N["Make List (Any)"]
    B["value1 · *"] -->|可选| N
    N -->|输出| Z["*"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 可选 | `value1` | `*` | 通配类型 |
| 输出 1 | `*` | `*` | 列表 |

<a name="node-157"></a>

### Make Mask Batch

工作流标识 `ImpactMakeMaskBatch`　·　菜单 `ImpactPack/Util`

```mermaid
flowchart LR
    N["Make Mask Batch"]
    B["mask1 · MASK"] -->|可选| N
    N -->|输出| Z["MASK"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 可选 | `mask1` | `MASK` | 遮罩 |
| 输出 1 | `MASK` | `MASK` | 遮罩 |

<a name="node-158"></a>

### Make Mask List

工作流标识 `ImpactMakeMaskList`　·　菜单 `ImpactPack/Util`

```mermaid
flowchart LR
    N["Make Mask List"]
    A["mask1 · MASK"] -->|必填| N
    N -->|输出| Z["MASK"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `mask1` | `MASK` | 遮罩 |
| 输出 1 | `MASK` | `MASK` | 列表 |

<a name="node-159"></a>

### Picker (SEGS)

工作流标识 `ImpactSEGSPicker`　·　菜单 `ImpactPack/Util`

```mermaid
flowchart LR
    N["Picker (SEGS)"]
    A["picks · STRING<br/>segs · SEGS"] -->|必填| N
    B["fallback_image_opt · IMAGE"] -->|可选| N
    N -->|输出| Z["SEGS"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `picks` | `STRING` | 文本 |
| 必填 | `segs` | `SEGS` | — |
| 可选 | `fallback_image_opt` | `IMAGE` | 图像批次 |
| 输出 1 | `SEGS` | `SEGS` | — |

<a name="node-160"></a>

### Preview Bridge (Image)

工作流标识 `PreviewBridge`　·　菜单 `ImpactPack/Util`

```mermaid
flowchart LR
    N["Preview Bridge (Image)"]
    A["images · IMAGE<br/>image · STRING"] -->|必填| N
    B["block · BOOLEAN<br/>restore_mask · COMBO"] -->|可选| N
    N -->|输出| Z["IMAGE<br/>MASK"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `images` | `IMAGE` | 图像批次 |
| 必填 | `image` | `STRING` | 文本 |
| 可选 | `block` | `BOOLEAN` | 布尔值 |
| 可选 | `restore_mask` | `COMBO` | 下拉选项 |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |
| 输出 2 | `MASK` | `MASK` | 遮罩 |

可作为工作流执行终点。

[返回节点索引](../README.md#catalog)　·　[上一页](ports-15.md)　·　[下一页](ports-17.md)
