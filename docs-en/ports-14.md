# Impact Pack · Node reference

[Node index](nodes.md) · [Previous](ports-13.md) · [Next](ports-15.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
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

Workflow ID `ImpactDecomposeSEGS` · Menu `ImpactPack/Util`

![Decompose (SEGS) · wiring diagram](../docs-cn/art/node-131.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `segs` | `SEGS` | — |
| Output 1 | `SEGS_HEADER` | `SEGS_HEADER` | — |
| Output 2 | `SEG_ELT` | `SEG_ELT` | List |

<a name="node-132"></a>

### Dilate Mask

Workflow ID `ImpactDilateMask` · Menu `ImpactPack/Util`

![Dilate Mask · wiring diagram](../docs-cn/art/node-132.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `mask` | `MASK` | Mask |
| Required | `dilation` | `INT` | -512 to 512 |
| Output 1 | `MASK` | `MASK` | Mask |

<a name="node-133"></a>

### Dilate Mask (SEG\_ELT)

Workflow ID `ImpactDilate_Mask_SEG_ELT` · Menu `ImpactPack/Util`

![Dilate Mask (SEG_ELT) · wiring diagram](../docs-cn/art/node-133.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `seg_elt` | `SEG_ELT` | — |
| Required | `dilation` | `INT` | -512 to 512 |
| Output 1 | `SEG_ELT` | `SEG_ELT` | — |

<a name="node-134"></a>

### Dilate Mask (SEGS)

Workflow ID `ImpactDilateMaskInSEGS` · Menu `ImpactPack/Util`

![Dilate Mask (SEGS) · wiring diagram](../docs-cn/art/node-134.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `segs` | `SEGS` | — |
| Required | `dilation` | `INT` | -512 to 512 |
| Output 1 | `SEGS` | `SEGS` | — |

<a name="node-135"></a>

### Edit SEG\_ELT

Workflow ID `ImpactEdit_SEG_ELT` · Menu `ImpactPack/Util`

![Edit SEG_ELT · wiring diagram](../docs-cn/art/node-135.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `seg_elt` | `SEG_ELT` | — |
| Optional | `cropped_image_opt` | `IMAGE` | Image batch |
| Optional | `cropped_mask_opt` | `MASK` | Mask |
| Optional | `crop_region_opt` | `SEG_ELT_crop_region` | — |
| Optional | `bbox_opt` | `SEG_ELT_bbox` | — |
| Optional | `control_net_wrapper_opt` | `SEG_ELT_control_net_wrapper` | — |
| Optional | `confidence_opt` | `FLOAT` | Connected input |
| Optional | `label_opt` | `STRING` | Connected input |
| Output 1 | `SEG_ELT` | `SEG_ELT` | — |

<a name="node-136"></a>

### EmptySegs

Workflow ID `EmptySegs` · Menu `ImpactPack/Util`

![EmptySegs · wiring diagram](../docs-cn/art/node-136.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Output 1 | `SEGS` | `SEGS` | — |

<a name="node-137"></a>

### Execution Order Controller

Workflow ID `ImpactExecutionOrderController` · Menu `ImpactPack/Util`

![Execution Order Controller · wiring diagram](../docs-cn/art/node-137.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `signal` | `*` | Wildcard |
| Required | `value` | `*` | Wildcard |
| Output 1 | `signal` | `*` | Wildcard |
| Output 2 | `value` | `*` | Wildcard |

<a name="node-138"></a>

### From SEG\_ELT

Workflow ID `ImpactFrom_SEG_ELT` · Menu `ImpactPack/Util`

![From SEG_ELT · wiring diagram](../docs-cn/art/node-138.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `seg_elt` | `SEG_ELT` | — |
| Output 1 | `seg_elt` | `SEG_ELT` | — |
| Output 2 | `cropped_image` | `IMAGE` | Image batch |
| Output 3 | `cropped_mask` | `MASK` | Mask |
| Output 4 | `crop_region` | `SEG_ELT_crop_region` | — |
| Output 5 | `bbox` | `SEG_ELT_bbox` | — |
| Output 6 | `control_net_wrapper` | `SEG_ELT_control_net_wrapper` | — |
| Output 7 | `confidence` | `FLOAT` | Float |
| Output 8 | `label` | `STRING` | Text |

<a name="node-139"></a>

### From SEG\_ELT bbox

Workflow ID `ImpactFrom_SEG_ELT_bbox` · Menu `ImpactPack/Util`

![From SEG_ELT bbox · wiring diagram](../docs-cn/art/node-139.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `bbox` | `SEG_ELT_bbox` | — |
| Output 1 | `left` | `INT` | Integer |
| Output 2 | `top` | `INT` | Integer |
| Output 3 | `right` | `INT` | Integer |
| Output 4 | `bottom` | `INT` | Integer |

<a name="node-140"></a>

### From SEG\_ELT crop\_region

Workflow ID `ImpactFrom_SEG_ELT_crop_region` · Menu `ImpactPack/Util`

![From SEG_ELT crop_region · wiring diagram](../docs-cn/art/node-140.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `crop_region` | `SEG_ELT_crop_region` | — |
| Output 1 | `left` | `INT` | Integer |
| Output 2 | `top` | `INT` | Integer |
| Output 3 | `right` | `INT` | Integer |
| Output 4 | `bottom` | `INT` | Integer |

[Node index](nodes.md) · [Previous](ports-13.md) · [Next](ports-15.md)
