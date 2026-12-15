# Impact Pack · Node reference

[Node index](nodes.md) · [Previous](ports-07.md) · [Next](ports-09.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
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

Workflow ID `ImpactSegsAndMask` · Menu `ImpactPack/Operation`

![Pixelwise(SEGS & MASK) · wiring diagram](../docs-cn/art/node-071.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `segs` | `SEGS` | — |
| Required | `mask` | `MASK` | Mask |
| Output 1 | `SEGS` | `SEGS` | — |

<a name="node-72"></a>

### Pixelwise(SEGS &amp; MASKS ForEach)

Workflow ID `ImpactSegsAndMaskForEach` · Menu `ImpactPack/Operation`

![Pixelwise(SEGS & MASKS ForEach) · wiring diagram](../docs-cn/art/node-072.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `segs` | `SEGS` | — |
| Required | `masks` | `MASK` | Mask |
| Output 1 | `SEGS` | `SEGS` | — |

<a name="node-73"></a>

### Pixelwise(SEGS &amp; SEGS)

Workflow ID `BitwiseAndMaskForEach` · Menu `ImpactPack/Operation`

![Pixelwise(SEGS & SEGS) · wiring diagram](../docs-cn/art/node-073.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `base_segs` | `SEGS` | — |
| Required | `mask_segs` | `SEGS` | — |
| Output 1 | `SEGS` | `SEGS` | — |

<a name="node-74"></a>

### Pixelwise(SEGS - SEGS)

Workflow ID `SubtractMaskForEach` · Menu `ImpactPack/Operation`

![Pixelwise(SEGS - SEGS) · wiring diagram](../docs-cn/art/node-074.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `base_segs` | `SEGS` | — |
| Required | `mask_segs` | `SEGS` | — |
| Output 1 | `SEGS` | `SEGS` | — |

<a name="node-75"></a>

### SEGS to MASK (combined)

Workflow ID `SegsToCombinedMask` · Menu `ImpactPack/Operation`

![SEGS to MASK (combined) · wiring diagram](../docs-cn/art/node-075.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `segs` | `SEGS` | — |
| Output 1 | `MASK` | `MASK` | Mask |

<a name="node-76"></a>

### ToBinaryMask

Workflow ID `ToBinaryMask` · Menu `ImpactPack/Operation`

![ToBinaryMask · wiring diagram](../docs-cn/art/node-076.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `mask` | `MASK` | Mask |
| Required | `threshold` | `INT` | 1 to 255 |
| Output 1 | `MASK` | `MASK` | Mask |

<a name="node-77"></a>

### Any PIPE -&gt; BasicPipe

Workflow ID `AnyPipeToBasic` · Menu `ImpactPack/Pipe`

![Any PIPE -> BasicPipe · wiring diagram](../docs-cn/art/node-077.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `any_pipe` | `*` | Wildcard |
| Output 1 | `basic_pipe` | `BASIC_PIPE` | — |

<a name="node-78"></a>

### BasicPipe -&gt; DetailerPipe

Workflow ID `BasicPipeToDetailerPipe` · Menu `ImpactPack/Pipe`

![BasicPipe -> DetailerPipe · wiring diagram](../docs-cn/art/node-078.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `basic_pipe` | `BASIC_PIPE` | — |
| Required | `bbox_detector` | `BBOX_DETECTOR` | — |
| Required | `wildcard` | `STRING` | Text |
| Required | `Select to add LoRA` | `COMBO` | Dropdown |
| Required | `Select to add Wildcard` | `COMBO` | Dropdown |
| Optional | `sam_model_opt` | `SAM_MODEL` | — |
| Optional | `segm_detector_opt` | `SEGM_DETECTOR` | — |
| Optional | `detailer_hook` | `DETAILER_HOOK` | — |
| Output 1 | `detailer_pipe` | `DETAILER_PIPE` | — |

<a name="node-79"></a>

### BasicPipe -&gt; DetailerPipe (SDXL)

Workflow ID `BasicPipeToDetailerPipeSDXL` · Menu `ImpactPack/Pipe`

![BasicPipe -> DetailerPipe (SDXL) · wiring diagram](../docs-cn/art/node-079.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `base_basic_pipe` | `BASIC_PIPE` | — |
| Required | `refiner_basic_pipe` | `BASIC_PIPE` | — |
| Required | `bbox_detector` | `BBOX_DETECTOR` | — |
| Required | `wildcard` | `STRING` | Text |
| Required | `Select to add LoRA` | `COMBO` | Dropdown |
| Required | `Select to add Wildcard` | `COMBO` | Dropdown |
| Optional | `sam_model_opt` | `SAM_MODEL` | — |
| Optional | `segm_detector_opt` | `SEGM_DETECTOR` | — |
| Optional | `detailer_hook` | `DETAILER_HOOK` | — |
| Output 1 | `detailer_pipe` | `DETAILER_PIPE` | — |

<a name="node-80"></a>

### DetailerPipe -&gt; BasicPipe

Workflow ID `DetailerPipeToBasicPipe` · Menu `ImpactPack/Pipe`

![DetailerPipe -> BasicPipe · wiring diagram](../docs-cn/art/node-080.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `detailer_pipe` | `DETAILER_PIPE` | — |
| Output 1 | `base_basic_pipe` | `BASIC_PIPE` | — |
| Output 2 | `refiner_basic_pipe` | `BASIC_PIPE` | — |

[Node index](nodes.md) · [Previous](ports-07.md) · [Next](ports-09.md)
