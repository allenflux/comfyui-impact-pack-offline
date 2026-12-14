# ComfyUI-Impact-Pack · 接线图册

[返回节点索引](../README.md#catalog)　·　[上一页](ports-03.md)　·　[下一页](ports-05.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [Simple Detector for Video (SEGS)](#node-31) | `ImpactSimpleDetectorSEGS_for_AD` | 10 / 4 | `SEGS` |
| [HF Transformers Classifier Provider](#node-32) | `ImpactHFTransformersClassifierProvider` | 3 / 0 | `TRANSFORMERS_CLASSIFIER` |
| [SEGS Classify](#node-33) | `ImpactSEGSClassify` | 4 / 1 | `SEGS` · `STRING` |
| [Control Bridge](#node-34) | `ImpactControlBridge` | 3 / 0 | `*` |
| [ImpactBoolean](#node-35) | `ImpactBoolean` | 1 / 0 | `BOOLEAN` |
| [ImpactCompare](#node-36) | `ImpactCompare` | 3 / 0 | `BOOLEAN` |
| [ImpactConditionalBranch](#node-37) | `ImpactConditionalBranch` | 3 / 0 | `*` |
| [ImpactConditionalBranchSelMode](#node-38) | `ImpactConditionalBranchSelMode` | 1 / 2 | `*` |
| [ImpactConditionalStopIteration](#node-39) | `ImpactConditionalStopIteration` | 1 / 0 | 执行终点 |
| [ImpactConvertDataType](#node-40) | `ImpactConvertDataType` | 1 / 0 | `STRING` · `FLOAT` · `INT` … |

<a name="node-31"></a>

### Simple Detector for Video (SEGS)

工作流标识 `ImpactSimpleDetectorSEGS_for_AD`　·　菜单 `ImpactPack/Detector`

```mermaid
flowchart LR
    N["Simple Detector for Video (SEGS)"]
    A["bbox_detector · BBOX_DETECTOR<br/>image_frames · IMAGE<br/>bbox_threshold · FLOAT<br/>bbox_dilation · INT<br/>另有 6 项"] -->|必填| N
    B["masking_mode · COMBO<br/>segs_pivot · COMBO<br/>sam_model_opt · SAM_MODEL<br/>segm_detector_opt · SEGM_DETECTOR"] -->|可选| N
    N -->|输出| Z["SEGS"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `bbox_detector` | `BBOX_DETECTOR` | — |
| 必填 | `image_frames` | `IMAGE` | 图像批次 |
| 必填 | `bbox_threshold` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `bbox_dilation` | `INT` | -255 ～ 255 |
| 必填 | `crop_factor` | `FLOAT` | 1.0 ～ 100 |
| 必填 | `drop_size` | `INT` | 1 ～ 16384 |
| 必填 | `sub_threshold` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `sub_dilation` | `INT` | -255 ～ 255 |
| 必填 | `sub_bbox_expansion` | `INT` | 0 ～ 1000 |
| 必填 | `sam_mask_hint_threshold` | `FLOAT` | 0.0 ～ 1.0 |
| 可选 | `masking_mode` | `COMBO` | 下拉选项 |
| 可选 | `segs_pivot` | `COMBO` | 下拉选项 |
| 可选 | `sam_model_opt` | `SAM_MODEL` | — |
| 可选 | `segm_detector_opt` | `SEGM_DETECTOR` | — |
| 输出 1 | `SEGS` | `SEGS` | — |

<a name="node-32"></a>

### HF Transformers Classifier Provider

工作流标识 `ImpactHFTransformersClassifierProvider`　·　菜单 `ImpactPack/HuggingFace`

```mermaid
flowchart LR
    N["HF Transformers Classifier Provider"]
    A["preset_repo_id · COMBO<br/>manual_repo_id · STRING<br/>device_mode · COMBO"] -->|必填| N
    N -->|输出| Z["TRANSFORMERS_CLASSIFIER"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `preset_repo_id` | `COMBO` | 下拉选项 |
| 必填 | `manual_repo_id` | `STRING` | 文本 |
| 必填 | `device_mode` | `COMBO` | 下拉选项 |
| 输出 1 | `TRANSFORMERS_CLASSIFIER` | `TRANSFORMERS_CLASSIFIER` | — |

<a name="node-33"></a>

### SEGS Classify

工作流标识 `ImpactSEGSClassify`　·　菜单 `ImpactPack/HuggingFace`

```mermaid
flowchart LR
    N["SEGS Classify"]
    A["classifier · TRANSFORMERS_CLASSIFIER<br/>segs · SEGS<br/>preset_expr · COMBO<br/>manual_expr · STRING"] -->|必填| N
    B["ref_image_opt · IMAGE"] -->|可选| N
    N -->|输出| Z["filtered_SEGS · SEGS<br/>remained_SEGS · SEGS<br/>detected_labels · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `classifier` | `TRANSFORMERS_CLASSIFIER` | — |
| 必填 | `segs` | `SEGS` | — |
| 必填 | `preset_expr` | `COMBO` | 下拉选项 |
| 必填 | `manual_expr` | `STRING` | 文本 |
| 可选 | `ref_image_opt` | `IMAGE` | 图像批次 |
| 输出 1 | `filtered_SEGS` | `SEGS` | — |
| 输出 2 | `remained_SEGS` | `SEGS` | — |
| 输出 3 | `detected_labels` | `STRING` | 列表 |

<a name="node-34"></a>

### Control Bridge

工作流标识 `ImpactControlBridge`　·　菜单 `ImpactPack/Logic`

```mermaid
flowchart LR
    N["Control Bridge"]
    A["value · *<br/>mode · BOOLEAN<br/>behavior · COMBO"] -->|必填| N
    N -->|输出| Z["value · *"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `value` | `*` | 通配类型 |
| 必填 | `mode` | `BOOLEAN` | 布尔值 |
| 必填 | `behavior` | `COMBO` | 下拉选项 |
| 输出 1 | `value` | `*` | 通配类型 |

可作为工作流执行终点。

<a name="node-35"></a>

### ImpactBoolean

工作流标识 `ImpactBoolean`　·　菜单 `ImpactPack/Logic`

```mermaid
flowchart LR
    N["ImpactBoolean"]
    A["value · BOOLEAN"] -->|必填| N
    N -->|输出| Z["BOOLEAN"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `value` | `BOOLEAN` | 布尔值 |
| 输出 1 | `BOOLEAN` | `BOOLEAN` | 布尔值 |

<a name="node-36"></a>

### ImpactCompare

工作流标识 `ImpactCompare`　·　菜单 `ImpactPack/Logic`

```mermaid
flowchart LR
    N["ImpactCompare"]
    A["cmp · COMBO<br/>a · *<br/>b · *"] -->|必填| N
    N -->|输出| Z["BOOLEAN"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `cmp` | `COMBO` | 下拉选项 |
| 必填 | `a` | `*` | 通配类型 |
| 必填 | `b` | `*` | 通配类型 |
| 输出 1 | `BOOLEAN` | `BOOLEAN` | 布尔值 |

<a name="node-37"></a>

### ImpactConditionalBranch

工作流标识 `ImpactConditionalBranch`　·　菜单 `ImpactPack/Logic`

```mermaid
flowchart LR
    N["ImpactConditionalBranch"]
    A["cond · BOOLEAN<br/>tt_value · *<br/>ff_value · *"] -->|必填| N
    N -->|输出| Z["*"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `cond` | `BOOLEAN` | 布尔值 |
| 必填 | `tt_value` | `*` | 通配类型 |
| 必填 | `ff_value` | `*` | 通配类型 |
| 输出 1 | `*` | `*` | 通配类型 |

<a name="node-38"></a>

### ImpactConditionalBranchSelMode

工作流标识 `ImpactConditionalBranchSelMode`　·　菜单 `ImpactPack/Logic`

```mermaid
flowchart LR
    N["ImpactConditionalBranchSelMode"]
    A["cond · BOOLEAN"] -->|必填| N
    B["tt_value · *<br/>ff_value · *"] -->|可选| N
    N -->|输出| Z["*"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `cond` | `BOOLEAN` | 布尔值 |
| 可选 | `tt_value` | `*` | 通配类型 |
| 可选 | `ff_value` | `*` | 通配类型 |
| 输出 1 | `*` | `*` | 通配类型 |

<a name="node-39"></a>

### ImpactConditionalStopIteration

工作流标识 `ImpactConditionalStopIteration`　·　菜单 `ImpactPack/Logic`

```mermaid
flowchart LR
    N["ImpactConditionalStopIteration"]
    A["cond · BOOLEAN"] -->|必填| N
    N --> Z["执行终点"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `cond` | `BOOLEAN` | 接线输入 |

可作为工作流执行终点。

<a name="node-40"></a>

### ImpactConvertDataType

工作流标识 `ImpactConvertDataType`　·　菜单 `ImpactPack/Logic`

```mermaid
flowchart LR
    N["ImpactConvertDataType"]
    A["value · *"] -->|必填| N
    N -->|输出| Z["STRING<br/>FLOAT<br/>INT<br/>BOOLEAN"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `value` | `*` | 通配类型 |
| 输出 1 | `STRING` | `STRING` | 文本 |
| 输出 2 | `FLOAT` | `FLOAT` | 浮点数 |
| 输出 3 | `INT` | `INT` | 整数 |
| 输出 4 | `BOOLEAN` | `BOOLEAN` | 布尔值 |

[返回节点索引](../README.md#catalog)　·　[上一页](ports-03.md)　·　[下一页](ports-05.md)
