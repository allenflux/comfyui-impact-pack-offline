# ComfyUI-Impact-Pack · 接线图册

[返回节点索引](../README.md#catalog)　·　[上一页](ports-13.md)　·　[下一页](ports-15.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [Decompose (SEGS)](#node-131) | `ImpactDecomposeSEGS` | 1 / 0 | `SEGS_HEADER` · `SEG_ELT` |
| [Dilate Mask](#node-132) | `ImpactDilateMask` | 2 / 0 | `MASK` |
| [Dilate Mask (SEG\_ELT)](#node-133) | `ImpactDilate_Mask_SEG_ELT` | 2 / 0 | `SEG_ELT` |
| [Dilate Mask (SEGS)](#node-134) | `ImpactDilateMaskInSEGS` | 2 / 0 | `SEGS` |
| [Edit SEG\_ELT](#node-135) | `ImpactEdit_SEG_ELT` | 1 / 7 | `SEG_ELT` |
| [EmptySegs](#node-136) | `EmptySegs` | 0 / 0 | `SEGS` |
| [Execution Order Controller](#node-137) | `ImpactExecutionOrderController` | 2 / 0 | `*` |
| [From SEG\_ELT](#node-138) | `ImpactFrom_SEG_ELT` | 1 / 0 | `SEG_ELT` · `IMAGE` · `MASK` … |
| [From SEG\_ELT bbox](#node-139) | `ImpactFrom_SEG_ELT_bbox` | 1 / 0 | `INT` |
| [From SEG\_ELT crop\_region](#node-140) | `ImpactFrom_SEG_ELT_crop_region` | 1 / 0 | `INT` |

<a name="node-131"></a>

### Decompose (SEGS)

工作流标识 `ImpactDecomposeSEGS`　·　菜单 `ImpactPack/Util`

```mermaid
flowchart LR
    N["Decompose (SEGS)"]
    A["segs · SEGS"] -->|必填| N
    N -->|输出| Z["SEGS_HEADER<br/>SEG_ELT"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `segs` | `SEGS` | — |
| 输出 1 | `SEGS_HEADER` | `SEGS_HEADER` | — |
| 输出 2 | `SEG_ELT` | `SEG_ELT` | 列表 |

<a name="node-132"></a>

### Dilate Mask

工作流标识 `ImpactDilateMask`　·　菜单 `ImpactPack/Util`

```mermaid
flowchart LR
    N["Dilate Mask"]
    A["mask · MASK<br/>dilation · INT"] -->|必填| N
    N -->|输出| Z["MASK"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `mask` | `MASK` | 遮罩 |
| 必填 | `dilation` | `INT` | -512 ～ 512 |
| 输出 1 | `MASK` | `MASK` | 遮罩 |

<a name="node-133"></a>

### Dilate Mask (SEG\_ELT)

工作流标识 `ImpactDilate_Mask_SEG_ELT`　·　菜单 `ImpactPack/Util`

```mermaid
flowchart LR
    N["Dilate Mask (SEG_ELT)"]
    A["seg_elt · SEG_ELT<br/>dilation · INT"] -->|必填| N
    N -->|输出| Z["SEG_ELT"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `seg_elt` | `SEG_ELT` | — |
| 必填 | `dilation` | `INT` | -512 ～ 512 |
| 输出 1 | `SEG_ELT` | `SEG_ELT` | — |

<a name="node-134"></a>

### Dilate Mask (SEGS)

工作流标识 `ImpactDilateMaskInSEGS`　·　菜单 `ImpactPack/Util`

```mermaid
flowchart LR
    N["Dilate Mask (SEGS)"]
    A["segs · SEGS<br/>dilation · INT"] -->|必填| N
    N -->|输出| Z["SEGS"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `segs` | `SEGS` | — |
| 必填 | `dilation` | `INT` | -512 ～ 512 |
| 输出 1 | `SEGS` | `SEGS` | — |

<a name="node-135"></a>

### Edit SEG\_ELT

工作流标识 `ImpactEdit_SEG_ELT`　·　菜单 `ImpactPack/Util`

```mermaid
flowchart LR
    N["Edit SEG_ELT"]
    A["seg_elt · SEG_ELT"] -->|必填| N
    B["cropped_image_opt · IMAGE<br/>cropped_mask_opt · MASK<br/>crop_region_opt · SEG_ELT_crop_region<br/>bbox_opt · SEG_ELT_bbox<br/>另有 3 项"] -->|可选| N
    N -->|输出| Z["SEG_ELT"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `seg_elt` | `SEG_ELT` | — |
| 可选 | `cropped_image_opt` | `IMAGE` | 图像批次 |
| 可选 | `cropped_mask_opt` | `MASK` | 遮罩 |
| 可选 | `crop_region_opt` | `SEG_ELT_crop_region` | — |
| 可选 | `bbox_opt` | `SEG_ELT_bbox` | — |
| 可选 | `control_net_wrapper_opt` | `SEG_ELT_control_net_wrapper` | — |
| 可选 | `confidence_opt` | `FLOAT` | 接线输入 |
| 可选 | `label_opt` | `STRING` | 接线输入 |
| 输出 1 | `SEG_ELT` | `SEG_ELT` | — |

<a name="node-136"></a>

### EmptySegs

工作流标识 `EmptySegs`　·　菜单 `ImpactPack/Util`

```mermaid
flowchart LR
    N["EmptySegs"]
    N -->|输出| Z["SEGS"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 输出 1 | `SEGS` | `SEGS` | — |

<a name="node-137"></a>

### Execution Order Controller

工作流标识 `ImpactExecutionOrderController`　·　菜单 `ImpactPack/Util`

```mermaid
flowchart LR
    N["Execution Order Controller"]
    A["signal · *<br/>value · *"] -->|必填| N
    N -->|输出| Z["signal · *<br/>value · *"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `signal` | `*` | 通配类型 |
| 必填 | `value` | `*` | 通配类型 |
| 输出 1 | `signal` | `*` | 通配类型 |
| 输出 2 | `value` | `*` | 通配类型 |

<a name="node-138"></a>

### From SEG\_ELT

工作流标识 `ImpactFrom_SEG_ELT`　·　菜单 `ImpactPack/Util`

```mermaid
flowchart LR
    N["From SEG_ELT"]
    A["seg_elt · SEG_ELT"] -->|必填| N
    N -->|输出| Z["seg_elt · SEG_ELT<br/>cropped_image · IMAGE<br/>cropped_mask · MASK<br/>crop_region · SEG_ELT_crop_region<br/>另有 4 项"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `seg_elt` | `SEG_ELT` | — |
| 输出 1 | `seg_elt` | `SEG_ELT` | — |
| 输出 2 | `cropped_image` | `IMAGE` | 图像批次 |
| 输出 3 | `cropped_mask` | `MASK` | 遮罩 |
| 输出 4 | `crop_region` | `SEG_ELT_crop_region` | — |
| 输出 5 | `bbox` | `SEG_ELT_bbox` | — |
| 输出 6 | `control_net_wrapper` | `SEG_ELT_control_net_wrapper` | — |
| 输出 7 | `confidence` | `FLOAT` | 浮点数 |
| 输出 8 | `label` | `STRING` | 文本 |

<a name="node-139"></a>

### From SEG\_ELT bbox

工作流标识 `ImpactFrom_SEG_ELT_bbox`　·　菜单 `ImpactPack/Util`

```mermaid
flowchart LR
    N["From SEG_ELT bbox"]
    A["bbox · SEG_ELT_bbox"] -->|必填| N
    N -->|输出| Z["left · INT<br/>top · INT<br/>right · INT<br/>bottom · INT"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `bbox` | `SEG_ELT_bbox` | — |
| 输出 1 | `left` | `INT` | 整数 |
| 输出 2 | `top` | `INT` | 整数 |
| 输出 3 | `right` | `INT` | 整数 |
| 输出 4 | `bottom` | `INT` | 整数 |

<a name="node-140"></a>

### From SEG\_ELT crop\_region

工作流标识 `ImpactFrom_SEG_ELT_crop_region`　·　菜单 `ImpactPack/Util`

```mermaid
flowchart LR
    N["From SEG_ELT crop_region"]
    A["crop_region · SEG_ELT_crop_region"] -->|必填| N
    N -->|输出| Z["left · INT<br/>top · INT<br/>right · INT<br/>bottom · INT"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `crop_region` | `SEG_ELT_crop_region` | — |
| 输出 1 | `left` | `INT` | 整数 |
| 输出 2 | `top` | `INT` | 整数 |
| 输出 3 | `right` | `INT` | 整数 |
| 输出 4 | `bottom` | `INT` | 整数 |

[返回节点索引](../README.md#catalog)　·　[上一页](ports-13.md)　·　[下一页](ports-15.md)
