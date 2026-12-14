# ComfyUI-Impact-Pack · 接线图册

[返回节点索引](../README.md#catalog)　·　[上一页](ports-08.md)　·　[下一页](ports-10.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [Edit BasicPipe](#node-81) | `EditBasicPipe` | 1 / 5 | `BASIC_PIPE` |
| [Edit DetailerPipe](#node-82) | `EditDetailerPipe` | 4 / 9 | `DETAILER_PIPE` |
| [Edit DetailerPipe (SDXL)](#node-83) | `EditDetailerPipeSDXL` | 4 / 13 | `DETAILER_PIPE` |
| [FromBasicPipe](#node-84) | `FromBasicPipe` | 1 / 0 | `MODEL` · `CLIP` · `VAE` … |
| [FromBasicPipe\_v2](#node-85) | `FromBasicPipe_v2` | 1 / 0 | `BASIC_PIPE` · `MODEL` · `CLIP` … |
| [FromDetailer (SDXL/pipe)](#node-86) | `FromDetailerPipeSDXL` | 1 / 0 | `DETAILER_PIPE` · `MODEL` · `CLIP` … |
| [FromDetailerPipe](#node-87) | `FromDetailerPipe` | 1 / 0 | `MODEL` · `CLIP` · `VAE` … |
| [FromDetailerPipe\_v2](#node-88) | `FromDetailerPipe_v2` | 1 / 0 | `DETAILER_PIPE` · `MODEL` · `CLIP` … |
| [ToBasicPipe](#node-89) | `ToBasicPipe` | 5 / 0 | `BASIC_PIPE` |
| [ToDetailerPipe](#node-90) | `ToDetailerPipe` | 9 / 3 | `DETAILER_PIPE` |

<a name="node-81"></a>

### Edit BasicPipe

工作流标识 `EditBasicPipe`　·　菜单 `ImpactPack/Pipe`

```mermaid
flowchart LR
    N["Edit BasicPipe"]
    A["basic_pipe · BASIC_PIPE"] -->|必填| N
    B["model · MODEL<br/>clip · CLIP<br/>vae · VAE<br/>positive · CONDITIONING<br/>另有 1 项"] -->|可选| N
    N -->|输出| Z["basic_pipe · BASIC_PIPE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `basic_pipe` | `BASIC_PIPE` | — |
| 可选 | `model` | `MODEL` | 扩散模型 |
| 可选 | `clip` | `CLIP` | 文本编码器 |
| 可选 | `vae` | `VAE` | 图像编解码器 |
| 可选 | `positive` | `CONDITIONING` | 条件数据 |
| 可选 | `negative` | `CONDITIONING` | 条件数据 |
| 输出 1 | `basic_pipe` | `BASIC_PIPE` | — |

<a name="node-82"></a>

### Edit DetailerPipe

工作流标识 `EditDetailerPipe`　·　菜单 `ImpactPack/Pipe`

```mermaid
flowchart LR
    N["Edit DetailerPipe"]
    A["detailer_pipe · DETAILER_PIPE<br/>wildcard · STRING<br/>Select to add LoRA · COMBO<br/>Select to add Wildcard · COMBO"] -->|必填| N
    B["model · MODEL<br/>clip · CLIP<br/>vae · VAE<br/>positive · CONDITIONING<br/>另有 5 项"] -->|可选| N
    N -->|输出| Z["detailer_pipe · DETAILER_PIPE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `detailer_pipe` | `DETAILER_PIPE` | — |
| 必填 | `wildcard` | `STRING` | 文本 |
| 必填 | `Select to add LoRA` | `COMBO` | 下拉选项 |
| 必填 | `Select to add Wildcard` | `COMBO` | 下拉选项 |
| 可选 | `model` | `MODEL` | 扩散模型 |
| 可选 | `clip` | `CLIP` | 文本编码器 |
| 可选 | `vae` | `VAE` | 图像编解码器 |
| 可选 | `positive` | `CONDITIONING` | 条件数据 |
| 可选 | `negative` | `CONDITIONING` | 条件数据 |
| 可选 | `bbox_detector` | `BBOX_DETECTOR` | — |
| 可选 | `sam_model` | `SAM_MODEL` | — |
| 可选 | `segm_detector` | `SEGM_DETECTOR` | — |
| 可选 | `detailer_hook` | `DETAILER_HOOK` | — |
| 输出 1 | `detailer_pipe` | `DETAILER_PIPE` | — |

<a name="node-83"></a>

### Edit DetailerPipe (SDXL)

工作流标识 `EditDetailerPipeSDXL`　·　菜单 `ImpactPack/Pipe`

```mermaid
flowchart LR
    N["Edit DetailerPipe (SDXL)"]
    A["detailer_pipe · DETAILER_PIPE<br/>wildcard · STRING<br/>Select to add LoRA · COMBO<br/>Select to add Wildcard · COMBO"] -->|必填| N
    B["model · MODEL<br/>clip · CLIP<br/>vae · VAE<br/>positive · CONDITIONING<br/>另有 9 项"] -->|可选| N
    N -->|输出| Z["detailer_pipe · DETAILER_PIPE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `detailer_pipe` | `DETAILER_PIPE` | — |
| 必填 | `wildcard` | `STRING` | 文本 |
| 必填 | `Select to add LoRA` | `COMBO` | 下拉选项 |
| 必填 | `Select to add Wildcard` | `COMBO` | 下拉选项 |
| 可选 | `model` | `MODEL` | 扩散模型 |
| 可选 | `clip` | `CLIP` | 文本编码器 |
| 可选 | `vae` | `VAE` | 图像编解码器 |
| 可选 | `positive` | `CONDITIONING` | 条件数据 |
| 可选 | `negative` | `CONDITIONING` | 条件数据 |
| 可选 | `refiner_model` | `MODEL` | 扩散模型 |
| 可选 | `refiner_clip` | `CLIP` | 文本编码器 |
| 可选 | `refiner_positive` | `CONDITIONING` | 条件数据 |
| 可选 | `refiner_negative` | `CONDITIONING` | 条件数据 |
| 可选 | `bbox_detector` | `BBOX_DETECTOR` | — |
| 可选 | `sam_model` | `SAM_MODEL` | — |
| 可选 | `segm_detector` | `SEGM_DETECTOR` | — |
| 可选 | `detailer_hook` | `DETAILER_HOOK` | — |
| 输出 1 | `detailer_pipe` | `DETAILER_PIPE` | — |

<a name="node-84"></a>

### FromBasicPipe

工作流标识 `FromBasicPipe`　·　菜单 `ImpactPack/Pipe`

```mermaid
flowchart LR
    N["FromBasicPipe"]
    A["basic_pipe · BASIC_PIPE"] -->|必填| N
    N -->|输出| Z["model · MODEL<br/>clip · CLIP<br/>vae · VAE<br/>positive · CONDITIONING<br/>另有 1 项"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `basic_pipe` | `BASIC_PIPE` | — |
| 输出 1 | `model` | `MODEL` | 扩散模型 |
| 输出 2 | `clip` | `CLIP` | 文本编码器 |
| 输出 3 | `vae` | `VAE` | 图像编解码器 |
| 输出 4 | `positive` | `CONDITIONING` | 条件数据 |
| 输出 5 | `negative` | `CONDITIONING` | 条件数据 |

<a name="node-85"></a>

### FromBasicPipe\_v2

工作流标识 `FromBasicPipe_v2`　·　菜单 `ImpactPack/Pipe`

```mermaid
flowchart LR
    N["FromBasicPipe_v2"]
    A["basic_pipe · BASIC_PIPE"] -->|必填| N
    N -->|输出| Z["basic_pipe · BASIC_PIPE<br/>model · MODEL<br/>clip · CLIP<br/>vae · VAE<br/>另有 2 项"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `basic_pipe` | `BASIC_PIPE` | — |
| 输出 1 | `basic_pipe` | `BASIC_PIPE` | — |
| 输出 2 | `model` | `MODEL` | 扩散模型 |
| 输出 3 | `clip` | `CLIP` | 文本编码器 |
| 输出 4 | `vae` | `VAE` | 图像编解码器 |
| 输出 5 | `positive` | `CONDITIONING` | 条件数据 |
| 输出 6 | `negative` | `CONDITIONING` | 条件数据 |

<a name="node-86"></a>

### FromDetailer (SDXL/pipe)

工作流标识 `FromDetailerPipeSDXL`　·　菜单 `ImpactPack/Pipe`

```mermaid
flowchart LR
    N["FromDetailer (SDXL/pipe)"]
    A["detailer_pipe · DETAILER_PIPE"] -->|必填| N
    N -->|输出| Z["detailer_pipe · DETAILER_PIPE<br/>model · MODEL<br/>clip · CLIP<br/>vae · VAE<br/>另有 10 项"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `detailer_pipe` | `DETAILER_PIPE` | — |
| 输出 1 | `detailer_pipe` | `DETAILER_PIPE` | — |
| 输出 2 | `model` | `MODEL` | 扩散模型 |
| 输出 3 | `clip` | `CLIP` | 文本编码器 |
| 输出 4 | `vae` | `VAE` | 图像编解码器 |
| 输出 5 | `positive` | `CONDITIONING` | 条件数据 |
| 输出 6 | `negative` | `CONDITIONING` | 条件数据 |
| 输出 7 | `bbox_detector` | `BBOX_DETECTOR` | — |
| 输出 8 | `sam_model_opt` | `SAM_MODEL` | — |
| 输出 9 | `segm_detector_opt` | `SEGM_DETECTOR` | — |
| 输出 10 | `detailer_hook` | `DETAILER_HOOK` | — |
| 输出 11 | `refiner_model` | `MODEL` | 扩散模型 |
| 输出 12 | `refiner_clip` | `CLIP` | 文本编码器 |
| 输出 13 | `refiner_positive` | `CONDITIONING` | 条件数据 |
| 输出 14 | `refiner_negative` | `CONDITIONING` | 条件数据 |

<a name="node-87"></a>

### FromDetailerPipe

工作流标识 `FromDetailerPipe`　·　菜单 `ImpactPack/Pipe`

```mermaid
flowchart LR
    N["FromDetailerPipe"]
    A["detailer_pipe · DETAILER_PIPE"] -->|必填| N
    N -->|输出| Z["model · MODEL<br/>clip · CLIP<br/>vae · VAE<br/>positive · CONDITIONING<br/>另有 5 项"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `detailer_pipe` | `DETAILER_PIPE` | — |
| 输出 1 | `model` | `MODEL` | 扩散模型 |
| 输出 2 | `clip` | `CLIP` | 文本编码器 |
| 输出 3 | `vae` | `VAE` | 图像编解码器 |
| 输出 4 | `positive` | `CONDITIONING` | 条件数据 |
| 输出 5 | `negative` | `CONDITIONING` | 条件数据 |
| 输出 6 | `bbox_detector` | `BBOX_DETECTOR` | — |
| 输出 7 | `sam_model_opt` | `SAM_MODEL` | — |
| 输出 8 | `segm_detector_opt` | `SEGM_DETECTOR` | — |
| 输出 9 | `detailer_hook` | `DETAILER_HOOK` | — |

<a name="node-88"></a>

### FromDetailerPipe\_v2

工作流标识 `FromDetailerPipe_v2`　·　菜单 `ImpactPack/Pipe`

```mermaid
flowchart LR
    N["FromDetailerPipe_v2"]
    A["detailer_pipe · DETAILER_PIPE"] -->|必填| N
    N -->|输出| Z["detailer_pipe · DETAILER_PIPE<br/>model · MODEL<br/>clip · CLIP<br/>vae · VAE<br/>另有 6 项"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `detailer_pipe` | `DETAILER_PIPE` | — |
| 输出 1 | `detailer_pipe` | `DETAILER_PIPE` | — |
| 输出 2 | `model` | `MODEL` | 扩散模型 |
| 输出 3 | `clip` | `CLIP` | 文本编码器 |
| 输出 4 | `vae` | `VAE` | 图像编解码器 |
| 输出 5 | `positive` | `CONDITIONING` | 条件数据 |
| 输出 6 | `negative` | `CONDITIONING` | 条件数据 |
| 输出 7 | `bbox_detector` | `BBOX_DETECTOR` | — |
| 输出 8 | `sam_model_opt` | `SAM_MODEL` | — |
| 输出 9 | `segm_detector_opt` | `SEGM_DETECTOR` | — |
| 输出 10 | `detailer_hook` | `DETAILER_HOOK` | — |

<a name="node-89"></a>

### ToBasicPipe

工作流标识 `ToBasicPipe`　·　菜单 `ImpactPack/Pipe`

```mermaid
flowchart LR
    N["ToBasicPipe"]
    A["model · MODEL<br/>clip · CLIP<br/>vae · VAE<br/>positive · CONDITIONING<br/>另有 1 项"] -->|必填| N
    N -->|输出| Z["basic_pipe · BASIC_PIPE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `model` | `MODEL` | 扩散模型 |
| 必填 | `clip` | `CLIP` | 文本编码器 |
| 必填 | `vae` | `VAE` | 图像编解码器 |
| 必填 | `positive` | `CONDITIONING` | 条件数据 |
| 必填 | `negative` | `CONDITIONING` | 条件数据 |
| 输出 1 | `basic_pipe` | `BASIC_PIPE` | — |

<a name="node-90"></a>

### ToDetailerPipe

工作流标识 `ToDetailerPipe`　·　菜单 `ImpactPack/Pipe`

```mermaid
flowchart LR
    N["ToDetailerPipe"]
    A["model · MODEL<br/>clip · CLIP<br/>vae · VAE<br/>positive · CONDITIONING<br/>另有 5 项"] -->|必填| N
    B["sam_model_opt · SAM_MODEL<br/>segm_detector_opt · SEGM_DETECTOR<br/>detailer_hook · DETAILER_HOOK"] -->|可选| N
    N -->|输出| Z["detailer_pipe · DETAILER_PIPE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `model` | `MODEL` | 扩散模型 |
| 必填 | `clip` | `CLIP` | 文本编码器 |
| 必填 | `vae` | `VAE` | 图像编解码器 |
| 必填 | `positive` | `CONDITIONING` | 条件数据 |
| 必填 | `negative` | `CONDITIONING` | 条件数据 |
| 必填 | `bbox_detector` | `BBOX_DETECTOR` | — |
| 必填 | `wildcard` | `STRING` | 文本 |
| 必填 | `Select to add LoRA` | `COMBO` | 下拉选项 |
| 必填 | `Select to add Wildcard` | `COMBO` | 下拉选项 |
| 可选 | `sam_model_opt` | `SAM_MODEL` | — |
| 可选 | `segm_detector_opt` | `SEGM_DETECTOR` | — |
| 可选 | `detailer_hook` | `DETAILER_HOOK` | — |
| 输出 1 | `detailer_pipe` | `DETAILER_PIPE` | — |

[返回节点索引](../README.md#catalog)　·　[上一页](ports-08.md)　·　[下一页](ports-10.md)
