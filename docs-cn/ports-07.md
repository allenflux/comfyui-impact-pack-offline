# Impact Pack · 接线图册

[返回节点索引](../README.md#catalog)　·　[上一页](ports-06.md)　·　[下一页](ports-08.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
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

工作流标识 `MasksToMaskList`　·　菜单 `ImpactPack/Operation`

![Mask Batch to Mask List · 接线图](art/node-061.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 可选 | `masks` | `MASK` | 遮罩 |
| 输出 1 | `MASK` | `MASK` | 列表 |

<a name="node-62"></a>

### Mask List to Mask Batch

工作流标识 `MaskListToMaskBatch`　·　菜单 `ImpactPack/Operation`

![Mask List to Mask Batch · 接线图](art/node-062.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `mask` | `MASK` | 遮罩 |
| 输出 1 | `MASK` | `MASK` | 遮罩 |

<a name="node-63"></a>

### Mask Rect Area

工作流标识 `MaskRectArea`　·　菜单 `ImpactPack/Operation`

![Mask Rect Area · 接线图](art/node-063.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `x` | `INT` | 0 ～ 100 |
| 必填 | `y` | `INT` | 0 ～ 100 |
| 必填 | `width` | `INT` | 0 ～ 100 |
| 必填 | `height` | `INT` | 0 ～ 100 |
| 必填 | `blur_radius` | `INT` | 整数 |
| 输出 1 | `MASK` | `MASK` | 遮罩 |

<a name="node-64"></a>

### Mask Rect Area (Advanced)

工作流标识 `MaskRectAreaAdvanced`　·　菜单 `ImpactPack/Operation`

![Mask Rect Area (Advanced) · 接线图](art/node-064.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `x` | `INT` | 整数 |
| 必填 | `y` | `INT` | 整数 |
| 必填 | `width` | `INT` | 整数 |
| 必填 | `height` | `INT` | 整数 |
| 必填 | `image_width` | `INT` | 整数 |
| 必填 | `image_height` | `INT` | 整数 |
| 必填 | `blur_radius` | `INT` | 整数 |
| 输出 1 | `MASK` | `MASK` | 遮罩 |

<a name="node-65"></a>

### MASK to SEGS

工作流标识 `MaskToSEGS`　·　菜单 `ImpactPack/Operation`

![MASK to SEGS · 接线图](art/node-065.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `mask` | `MASK` | 遮罩 |
| 必填 | `combined` | `BOOLEAN` | 布尔值 |
| 必填 | `crop_factor` | `FLOAT` | 1.0 ～ 100 |
| 必填 | `bbox_fill` | `BOOLEAN` | 布尔值 |
| 必填 | `drop_size` | `INT` | 1 ～ 16384 |
| 必填 | `contour_fill` | `BOOLEAN` | 布尔值 |
| 输出 1 | `SEGS` | `SEGS` | — |

<a name="node-66"></a>

### MASK to SEGS for Video

工作流标识 `MaskToSEGS_for_AnimateDiff`　·　菜单 `ImpactPack/Operation`

![MASK to SEGS for Video · 接线图](art/node-066.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `mask` | `MASK` | 遮罩 |
| 必填 | `combined` | `BOOLEAN` | 布尔值 |
| 必填 | `crop_factor` | `FLOAT` | 1.0 ～ 100 |
| 必填 | `bbox_fill` | `BOOLEAN` | 布尔值 |
| 必填 | `drop_size` | `INT` | 1 ～ 16384 |
| 必填 | `contour_fill` | `BOOLEAN` | 布尔值 |
| 输出 1 | `SEGS` | `SEGS` | — |

<a name="node-67"></a>

### MediaPipe FaceMesh to SEGS

工作流标识 `MediaPipeFaceMeshToSEGS`　·　菜单 `ImpactPack/Operation`

![MediaPipe FaceMesh to SEGS · 接线图](art/node-067.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `crop_factor` | `FLOAT` | 1.0 ～ 100 |
| 必填 | `bbox_fill` | `BOOLEAN` | 布尔值 |
| 必填 | `crop_min_size` | `INT` | 10 ～ 16384 |
| 必填 | `drop_size` | `INT` | 1 ～ 16384 |
| 必填 | `dilation` | `INT` | -512 ～ 512 |
| 必填 | `face` | `BOOLEAN` | 布尔值 |
| 必填 | `mouth` | `BOOLEAN` | 布尔值 |
| 必填 | `left_eyebrow` | `BOOLEAN` | 布尔值 |
| 必填 | `left_eye` | `BOOLEAN` | 布尔值 |
| 必填 | `left_pupil` | `BOOLEAN` | 布尔值 |
| 必填 | `right_eyebrow` | `BOOLEAN` | 布尔值 |
| 必填 | `right_eye` | `BOOLEAN` | 布尔值 |
| 必填 | `right_pupil` | `BOOLEAN` | 布尔值 |
| 输出 1 | `SEGS` | `SEGS` | — |

<a name="node-68"></a>

### Pixelwise(MASK &amp; MASK)

工作流标识 `BitwiseAndMask`　·　菜单 `ImpactPack/Operation`

![Pixelwise(MASK & MASK) · 接线图](art/node-068.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `mask1` | `MASK` | 遮罩 |
| 必填 | `mask2` | `MASK` | 遮罩 |
| 输出 1 | `MASK` | `MASK` | 遮罩 |

<a name="node-69"></a>

### Pixelwise(MASK + MASK)

工作流标识 `AddMask`　·　菜单 `ImpactPack/Operation`

![Pixelwise(MASK + MASK) · 接线图](art/node-069.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `mask1` | `MASK` | 遮罩 |
| 必填 | `mask2` | `MASK` | 遮罩 |
| 输出 1 | `MASK` | `MASK` | 遮罩 |

<a name="node-70"></a>

### Pixelwise(MASK - MASK)

工作流标识 `SubtractMask`　·　菜单 `ImpactPack/Operation`

![Pixelwise(MASK - MASK) · 接线图](art/node-070.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `mask1` | `MASK` | 遮罩 |
| 必填 | `mask2` | `MASK` | 遮罩 |
| 输出 1 | `MASK` | `MASK` | 遮罩 |

[返回节点索引](../README.md#catalog)　·　[上一页](ports-06.md)　·　[下一页](ports-08.md)
