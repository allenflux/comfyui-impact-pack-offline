# Impact Pack · 接线图册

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

![Decompose (SEGS) · 接线图](art/node-131.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `segs` | `SEGS` | — |
| 输出 1 | `SEGS_HEADER` | `SEGS_HEADER` | — |
| 输出 2 | `SEG_ELT` | `SEG_ELT` | 列表 |

<a name="node-132"></a>

### Dilate Mask

工作流标识 `ImpactDilateMask`　·　菜单 `ImpactPack/Util`

![Dilate Mask · 接线图](art/node-132.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `mask` | `MASK` | 遮罩 |
| 必填 | `dilation` | `INT` | -512 ～ 512 |
| 输出 1 | `MASK` | `MASK` | 遮罩 |

<a name="node-133"></a>

### Dilate Mask (SEG\_ELT)

工作流标识 `ImpactDilate_Mask_SEG_ELT`　·　菜单 `ImpactPack/Util`

![Dilate Mask (SEG_ELT) · 接线图](art/node-133.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `seg_elt` | `SEG_ELT` | — |
| 必填 | `dilation` | `INT` | -512 ～ 512 |
| 输出 1 | `SEG_ELT` | `SEG_ELT` | — |

<a name="node-134"></a>

### Dilate Mask (SEGS)

工作流标识 `ImpactDilateMaskInSEGS`　·　菜单 `ImpactPack/Util`

![Dilate Mask (SEGS) · 接线图](art/node-134.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `segs` | `SEGS` | — |
| 必填 | `dilation` | `INT` | -512 ～ 512 |
| 输出 1 | `SEGS` | `SEGS` | — |

<a name="node-135"></a>

### Edit SEG\_ELT

工作流标识 `ImpactEdit_SEG_ELT`　·　菜单 `ImpactPack/Util`

![Edit SEG_ELT · 接线图](art/node-135.svg)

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

![EmptySegs · 接线图](art/node-136.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 输出 1 | `SEGS` | `SEGS` | — |

<a name="node-137"></a>

### Execution Order Controller

工作流标识 `ImpactExecutionOrderController`　·　菜单 `ImpactPack/Util`

![Execution Order Controller · 接线图](art/node-137.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `signal` | `*` | 通配类型 |
| 必填 | `value` | `*` | 通配类型 |
| 输出 1 | `signal` | `*` | 通配类型 |
| 输出 2 | `value` | `*` | 通配类型 |

<a name="node-138"></a>

### From SEG\_ELT

工作流标识 `ImpactFrom_SEG_ELT`　·　菜单 `ImpactPack/Util`

![From SEG_ELT · 接线图](art/node-138.svg)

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

![From SEG_ELT bbox · 接线图](art/node-139.svg)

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

![From SEG_ELT crop_region · 接线图](art/node-140.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `crop_region` | `SEG_ELT_crop_region` | — |
| 输出 1 | `left` | `INT` | 整数 |
| 输出 2 | `top` | `INT` | 整数 |
| 输出 3 | `right` | `INT` | 整数 |
| 输出 4 | `bottom` | `INT` | 整数 |

[返回节点索引](../README.md#catalog)　·　[上一页](ports-13.md)　·　[下一页](ports-15.md)
