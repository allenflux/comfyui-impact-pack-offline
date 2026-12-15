# Impact Pack · Node reference

[Node index](nodes.md) · [Previous](ports-06.md) · [Next](ports-08.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [Mask Batch to Mask List](#node-61) | `MasksToMaskList` | 0 / 1 | `MASK` |
| [Mask List to Mask Batch](#node-62) | `MaskListToMaskBatch` | 1 / 0 | `MASK` |
| [Mask Rect Area](#node-63) | `MaskRectArea` | 5 / 0 | `MASK` |
| [Mask Rect Area (Advanced)](#node-64) | `MaskRectAreaAdvanced` | 7 / 0 | `MASK` |
| [MASK to SEGS](#node-65) | `MaskToSEGS` | 6 / 0 | `SEGS` |
| [MASK to SEGS for Video](#node-66) | `MaskToSEGS_for_AnimateDiff` | 6 / 0 | `SEGS` |
| [MediaPipe FaceMesh to SEGS](#node-67) | `MediaPipeFaceMeshToSEGS` | 14 / 0 | `SEGS` |
| [Pixelwise(MASK &amp; MASK)](#node-68) | `BitwiseAndMask` | 2 / 0 | `MASK` |
| [Pixelwise(MASK + MASK)](#node-69) | `AddMask` | 2 / 0 | `MASK` |
| [Pixelwise(MASK - MASK)](#node-70) | `SubtractMask` | 2 / 0 | `MASK` |

<a name="node-61"></a>

### Mask Batch to Mask List

Workflow ID `MasksToMaskList` · Menu `ImpactPack/Operation`

![Mask Batch to Mask List · wiring diagram](../docs-cn/art/node-061.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Optional | `masks` | `MASK` | Mask |
| Output 1 | `MASK` | `MASK` | List |

<a name="node-62"></a>

### Mask List to Mask Batch

Workflow ID `MaskListToMaskBatch` · Menu `ImpactPack/Operation`

![Mask List to Mask Batch · wiring diagram](../docs-cn/art/node-062.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `mask` | `MASK` | Mask |
| Output 1 | `MASK` | `MASK` | Mask |

<a name="node-63"></a>

### Mask Rect Area

Workflow ID `MaskRectArea` · Menu `ImpactPack/Operation`

![Mask Rect Area · wiring diagram](../docs-cn/art/node-063.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `x` | `INT` | 0 to 100 |
| Required | `y` | `INT` | 0 to 100 |
| Required | `width` | `INT` | 0 to 100 |
| Required | `height` | `INT` | 0 to 100 |
| Required | `blur_radius` | `INT` | Integer |
| Output 1 | `MASK` | `MASK` | Mask |

<a name="node-64"></a>

### Mask Rect Area (Advanced)

Workflow ID `MaskRectAreaAdvanced` · Menu `ImpactPack/Operation`

![Mask Rect Area (Advanced) · wiring diagram](../docs-cn/art/node-064.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `x` | `INT` | Integer |
| Required | `y` | `INT` | Integer |
| Required | `width` | `INT` | Integer |
| Required | `height` | `INT` | Integer |
| Required | `image_width` | `INT` | Integer |
| Required | `image_height` | `INT` | Integer |
| Required | `blur_radius` | `INT` | Integer |
| Output 1 | `MASK` | `MASK` | Mask |

<a name="node-65"></a>

### MASK to SEGS

Workflow ID `MaskToSEGS` · Menu `ImpactPack/Operation`

![MASK to SEGS · wiring diagram](../docs-cn/art/node-065.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `mask` | `MASK` | Mask |
| Required | `combined` | `BOOLEAN` | Boolean |
| Required | `crop_factor` | `FLOAT` | 1.0 to 100 |
| Required | `bbox_fill` | `BOOLEAN` | Boolean |
| Required | `drop_size` | `INT` | 1 to 16384 |
| Required | `contour_fill` | `BOOLEAN` | Boolean |
| Output 1 | `SEGS` | `SEGS` | — |

<a name="node-66"></a>

### MASK to SEGS for Video

Workflow ID `MaskToSEGS_for_AnimateDiff` · Menu `ImpactPack/Operation`

![MASK to SEGS for Video · wiring diagram](../docs-cn/art/node-066.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `mask` | `MASK` | Mask |
| Required | `combined` | `BOOLEAN` | Boolean |
| Required | `crop_factor` | `FLOAT` | 1.0 to 100 |
| Required | `bbox_fill` | `BOOLEAN` | Boolean |
| Required | `drop_size` | `INT` | 1 to 16384 |
| Required | `contour_fill` | `BOOLEAN` | Boolean |
| Output 1 | `SEGS` | `SEGS` | — |

<a name="node-67"></a>

### MediaPipe FaceMesh to SEGS

Workflow ID `MediaPipeFaceMeshToSEGS` · Menu `ImpactPack/Operation`

![MediaPipe FaceMesh to SEGS · wiring diagram](../docs-cn/art/node-067.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Required | `crop_factor` | `FLOAT` | 1.0 to 100 |
| Required | `bbox_fill` | `BOOLEAN` | Boolean |
| Required | `crop_min_size` | `INT` | 10 to 16384 |
| Required | `drop_size` | `INT` | 1 to 16384 |
| Required | `dilation` | `INT` | -512 to 512 |
| Required | `face` | `BOOLEAN` | Boolean |
| Required | `mouth` | `BOOLEAN` | Boolean |
| Required | `left_eyebrow` | `BOOLEAN` | Boolean |
| Required | `left_eye` | `BOOLEAN` | Boolean |
| Required | `left_pupil` | `BOOLEAN` | Boolean |
| Required | `right_eyebrow` | `BOOLEAN` | Boolean |
| Required | `right_eye` | `BOOLEAN` | Boolean |
| Required | `right_pupil` | `BOOLEAN` | Boolean |
| Output 1 | `SEGS` | `SEGS` | — |

<a name="node-68"></a>

### Pixelwise(MASK &amp; MASK)

Workflow ID `BitwiseAndMask` · Menu `ImpactPack/Operation`

![Pixelwise(MASK & MASK) · wiring diagram](../docs-cn/art/node-068.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `mask1` | `MASK` | Mask |
| Required | `mask2` | `MASK` | Mask |
| Output 1 | `MASK` | `MASK` | Mask |

<a name="node-69"></a>

### Pixelwise(MASK + MASK)

Workflow ID `AddMask` · Menu `ImpactPack/Operation`

![Pixelwise(MASK + MASK) · wiring diagram](../docs-cn/art/node-069.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `mask1` | `MASK` | Mask |
| Required | `mask2` | `MASK` | Mask |
| Output 1 | `MASK` | `MASK` | Mask |

<a name="node-70"></a>

### Pixelwise(MASK - MASK)

Workflow ID `SubtractMask` · Menu `ImpactPack/Operation`

![Pixelwise(MASK - MASK) · wiring diagram](../docs-cn/art/node-070.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `mask1` | `MASK` | Mask |
| Required | `mask2` | `MASK` | Mask |
| Output 1 | `MASK` | `MASK` | Mask |

[Node index](nodes.md) · [Previous](ports-06.md) · [Next](ports-08.md)
