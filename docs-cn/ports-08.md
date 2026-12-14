# ComfyUI-Impact-Pack · 接线图册

[返回节点索引](../README.md#catalog)　·　[上一页](ports-07.md)　·　[下一页](ports-09.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [Pixelwise(SEGS &amp; MASK)](#node-71) | `ImpactSegsAndMask` | 2 / 0 | `SEGS` |
| [Pixelwise(SEGS &amp; MASKS ForEach)](#node-72) | `ImpactSegsAndMaskForEach` | 2 / 0 | `SEGS` |
| [Pixelwise(SEGS &amp; SEGS)](#node-73) | `BitwiseAndMaskForEach` | 2 / 0 | `SEGS` |
| [Pixelwise(SEGS - SEGS)](#node-74) | `SubtractMaskForEach` | 2 / 0 | `SEGS` |
| [SEGS to MASK (combined)](#node-75) | `SegsToCombinedMask` | 1 / 0 | `MASK` |
| [ToBinaryMask](#node-76) | `ToBinaryMask` | 2 / 0 | `MASK` |
| [Any PIPE -&gt; BasicPipe](#node-77) | `AnyPipeToBasic` | 1 / 0 | `BASIC_PIPE` |
| [BasicPipe -&gt; DetailerPipe](#node-78) | `BasicPipeToDetailerPipe` | 5 / 3 | `DETAILER_PIPE` |
| [BasicPipe -&gt; DetailerPipe (SDXL)](#node-79) | `BasicPipeToDetailerPipeSDXL` | 6 / 3 | `DETAILER_PIPE` |
| [DetailerPipe -&gt; BasicPipe](#node-80) | `DetailerPipeToBasicPipe` | 1 / 0 | `BASIC_PIPE` |

<a name="node-71"></a>

### Pixelwise(SEGS &amp; MASK)

工作流标识 `ImpactSegsAndMask`　·　菜单 `ImpactPack/Operation`

```mermaid
flowchart LR
    N["Pixelwise(SEGS   MASK)"]
    A["segs · SEGS<br/>mask · MASK"] -->|必填| N
    N -->|输出| Z["SEGS"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `segs` | `SEGS` | — |
| 必填 | `mask` | `MASK` | 遮罩 |
| 输出 1 | `SEGS` | `SEGS` | — |

<a name="node-72"></a>

### Pixelwise(SEGS &amp; MASKS ForEach)

工作流标识 `ImpactSegsAndMaskForEach`　·　菜单 `ImpactPack/Operation`

```mermaid
flowchart LR
    N["Pixelwise(SEGS   MASKS ForEach)"]
    A["segs · SEGS<br/>masks · MASK"] -->|必填| N
    N -->|输出| Z["SEGS"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `segs` | `SEGS` | — |
| 必填 | `masks` | `MASK` | 遮罩 |
| 输出 1 | `SEGS` | `SEGS` | — |

<a name="node-73"></a>

### Pixelwise(SEGS &amp; SEGS)

工作流标识 `BitwiseAndMaskForEach`　·　菜单 `ImpactPack/Operation`

```mermaid
flowchart LR
    N["Pixelwise(SEGS   SEGS)"]
    A["base_segs · SEGS<br/>mask_segs · SEGS"] -->|必填| N
    N -->|输出| Z["SEGS"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `base_segs` | `SEGS` | — |
| 必填 | `mask_segs` | `SEGS` | — |
| 输出 1 | `SEGS` | `SEGS` | — |

<a name="node-74"></a>

### Pixelwise(SEGS - SEGS)

工作流标识 `SubtractMaskForEach`　·　菜单 `ImpactPack/Operation`

```mermaid
flowchart LR
    N["Pixelwise(SEGS - SEGS)"]
    A["base_segs · SEGS<br/>mask_segs · SEGS"] -->|必填| N
    N -->|输出| Z["SEGS"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `base_segs` | `SEGS` | — |
| 必填 | `mask_segs` | `SEGS` | — |
| 输出 1 | `SEGS` | `SEGS` | — |

<a name="node-75"></a>

### SEGS to MASK (combined)

工作流标识 `SegsToCombinedMask`　·　菜单 `ImpactPack/Operation`

```mermaid
flowchart LR
    N["SEGS to MASK (combined)"]
    A["segs · SEGS"] -->|必填| N
    N -->|输出| Z["MASK"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `segs` | `SEGS` | — |
| 输出 1 | `MASK` | `MASK` | 遮罩 |

<a name="node-76"></a>

### ToBinaryMask

工作流标识 `ToBinaryMask`　·　菜单 `ImpactPack/Operation`

```mermaid
flowchart LR
    N["ToBinaryMask"]
    A["mask · MASK<br/>threshold · INT"] -->|必填| N
    N -->|输出| Z["MASK"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `mask` | `MASK` | 遮罩 |
| 必填 | `threshold` | `INT` | 1 ～ 255 |
| 输出 1 | `MASK` | `MASK` | 遮罩 |

<a name="node-77"></a>

### Any PIPE -&gt; BasicPipe

工作流标识 `AnyPipeToBasic`　·　菜单 `ImpactPack/Pipe`

```mermaid
flowchart LR
    N["Any PIPE -  BasicPipe"]
    A["any_pipe · *"] -->|必填| N
    N -->|输出| Z["basic_pipe · BASIC_PIPE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `any_pipe` | `*` | 通配类型 |
| 输出 1 | `basic_pipe` | `BASIC_PIPE` | — |

<a name="node-78"></a>

### BasicPipe -&gt; DetailerPipe

工作流标识 `BasicPipeToDetailerPipe`　·　菜单 `ImpactPack/Pipe`

```mermaid
flowchart LR
    N["BasicPipe -  DetailerPipe"]
    A["basic_pipe · BASIC_PIPE<br/>bbox_detector · BBOX_DETECTOR<br/>wildcard · STRING<br/>Select to add LoRA · COMBO<br/>另有 1 项"] -->|必填| N
    B["sam_model_opt · SAM_MODEL<br/>segm_detector_opt · SEGM_DETECTOR<br/>detailer_hook · DETAILER_HOOK"] -->|可选| N
    N -->|输出| Z["detailer_pipe · DETAILER_PIPE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `basic_pipe` | `BASIC_PIPE` | — |
| 必填 | `bbox_detector` | `BBOX_DETECTOR` | — |
| 必填 | `wildcard` | `STRING` | 文本 |
| 必填 | `Select to add LoRA` | `COMBO` | 下拉选项 |
| 必填 | `Select to add Wildcard` | `COMBO` | 下拉选项 |
| 可选 | `sam_model_opt` | `SAM_MODEL` | — |
| 可选 | `segm_detector_opt` | `SEGM_DETECTOR` | — |
| 可选 | `detailer_hook` | `DETAILER_HOOK` | — |
| 输出 1 | `detailer_pipe` | `DETAILER_PIPE` | — |

<a name="node-79"></a>

### BasicPipe -&gt; DetailerPipe (SDXL)

工作流标识 `BasicPipeToDetailerPipeSDXL`　·　菜单 `ImpactPack/Pipe`

```mermaid
flowchart LR
    N["BasicPipe -  DetailerPipe (SDXL)"]
    A["base_basic_pipe · BASIC_PIPE<br/>refiner_basic_pipe · BASIC_PIPE<br/>bbox_detector · BBOX_DETECTOR<br/>wildcard · STRING<br/>另有 2 项"] -->|必填| N
    B["sam_model_opt · SAM_MODEL<br/>segm_detector_opt · SEGM_DETECTOR<br/>detailer_hook · DETAILER_HOOK"] -->|可选| N
    N -->|输出| Z["detailer_pipe · DETAILER_PIPE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `base_basic_pipe` | `BASIC_PIPE` | — |
| 必填 | `refiner_basic_pipe` | `BASIC_PIPE` | — |
| 必填 | `bbox_detector` | `BBOX_DETECTOR` | — |
| 必填 | `wildcard` | `STRING` | 文本 |
| 必填 | `Select to add LoRA` | `COMBO` | 下拉选项 |
| 必填 | `Select to add Wildcard` | `COMBO` | 下拉选项 |
| 可选 | `sam_model_opt` | `SAM_MODEL` | — |
| 可选 | `segm_detector_opt` | `SEGM_DETECTOR` | — |
| 可选 | `detailer_hook` | `DETAILER_HOOK` | — |
| 输出 1 | `detailer_pipe` | `DETAILER_PIPE` | — |

<a name="node-80"></a>

### DetailerPipe -&gt; BasicPipe

工作流标识 `DetailerPipeToBasicPipe`　·　菜单 `ImpactPack/Pipe`

```mermaid
flowchart LR
    N["DetailerPipe -  BasicPipe"]
    A["detailer_pipe · DETAILER_PIPE"] -->|必填| N
    N -->|输出| Z["base_basic_pipe · BASIC_PIPE<br/>refiner_basic_pipe · BASIC_PIPE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `detailer_pipe` | `DETAILER_PIPE` | — |
| 输出 1 | `base_basic_pipe` | `BASIC_PIPE` | — |
| 输出 2 | `refiner_basic_pipe` | `BASIC_PIPE` | — |

[返回节点索引](../README.md#catalog)　·　[上一页](ports-07.md)　·　[下一页](ports-09.md)
