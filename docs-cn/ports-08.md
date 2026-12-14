# Impact Pack · 接线图册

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

![Pixelwise(SEGS & MASK) · 接线图](art/node-071.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `segs` | `SEGS` | — |
| 必填 | `mask` | `MASK` | 遮罩 |
| 输出 1 | `SEGS` | `SEGS` | — |

<a name="node-72"></a>

### Pixelwise(SEGS &amp; MASKS ForEach)

工作流标识 `ImpactSegsAndMaskForEach`　·　菜单 `ImpactPack/Operation`

![Pixelwise(SEGS & MASKS ForEach) · 接线图](art/node-072.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `segs` | `SEGS` | — |
| 必填 | `masks` | `MASK` | 遮罩 |
| 输出 1 | `SEGS` | `SEGS` | — |

<a name="node-73"></a>

### Pixelwise(SEGS &amp; SEGS)

工作流标识 `BitwiseAndMaskForEach`　·　菜单 `ImpactPack/Operation`

![Pixelwise(SEGS & SEGS) · 接线图](art/node-073.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `base_segs` | `SEGS` | — |
| 必填 | `mask_segs` | `SEGS` | — |
| 输出 1 | `SEGS` | `SEGS` | — |

<a name="node-74"></a>

### Pixelwise(SEGS - SEGS)

工作流标识 `SubtractMaskForEach`　·　菜单 `ImpactPack/Operation`

![Pixelwise(SEGS - SEGS) · 接线图](art/node-074.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `base_segs` | `SEGS` | — |
| 必填 | `mask_segs` | `SEGS` | — |
| 输出 1 | `SEGS` | `SEGS` | — |

<a name="node-75"></a>

### SEGS to MASK (combined)

工作流标识 `SegsToCombinedMask`　·　菜单 `ImpactPack/Operation`

![SEGS to MASK (combined) · 接线图](art/node-075.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `segs` | `SEGS` | — |
| 输出 1 | `MASK` | `MASK` | 遮罩 |

<a name="node-76"></a>

### ToBinaryMask

工作流标识 `ToBinaryMask`　·　菜单 `ImpactPack/Operation`

![ToBinaryMask · 接线图](art/node-076.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `mask` | `MASK` | 遮罩 |
| 必填 | `threshold` | `INT` | 1 ～ 255 |
| 输出 1 | `MASK` | `MASK` | 遮罩 |

<a name="node-77"></a>

### Any PIPE -&gt; BasicPipe

工作流标识 `AnyPipeToBasic`　·　菜单 `ImpactPack/Pipe`

![Any PIPE -> BasicPipe · 接线图](art/node-077.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `any_pipe` | `*` | 通配类型 |
| 输出 1 | `basic_pipe` | `BASIC_PIPE` | — |

<a name="node-78"></a>

### BasicPipe -&gt; DetailerPipe

工作流标识 `BasicPipeToDetailerPipe`　·　菜单 `ImpactPack/Pipe`

![BasicPipe -> DetailerPipe · 接线图](art/node-078.svg)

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

![BasicPipe -> DetailerPipe (SDXL) · 接线图](art/node-079.svg)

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

![DetailerPipe -> BasicPipe · 接线图](art/node-080.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `detailer_pipe` | `DETAILER_PIPE` | — |
| 输出 1 | `base_basic_pipe` | `BASIC_PIPE` | — |
| 输出 2 | `refiner_basic_pipe` | `BASIC_PIPE` | — |

[返回节点索引](../README.md#catalog)　·　[上一页](ports-07.md)　·　[下一页](ports-09.md)
