# Impact Pack · 接线图册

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

![Edit BasicPipe · 接线图](art/node-081.svg)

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

![Edit DetailerPipe · 接线图](art/node-082.svg)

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

![Edit DetailerPipe (SDXL) · 接线图](art/node-083.svg)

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

![FromBasicPipe · 接线图](art/node-084.svg)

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

![FromBasicPipe_v2 · 接线图](art/node-085.svg)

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

![FromDetailer (SDXL/pipe) · 接线图](art/node-086.svg)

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

![FromDetailerPipe · 接线图](art/node-087.svg)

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

![FromDetailerPipe_v2 · 接线图](art/node-088.svg)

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

![ToBasicPipe · 接线图](art/node-089.svg)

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

![ToDetailerPipe · 接线图](art/node-090.svg)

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
