# Impact Pack · Node reference

[Node index](nodes.md) · [Previous](ports-03.md) · [Next](ports-05.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [Simple Detector for Video (SEGS)](#node-31) | `ImpactSimpleDetectorSEGS_for_AD` | 10 / 4 | `SEGS` |
| [HF Transformers Classifier Provider](#node-32) | `ImpactHFTransformersClassifierProvider` | 3 / 0 | `TRANSFORMERS_CLASSIFIER` |
| [SEGS Classify](#node-33) | `ImpactSEGSClassify` | 4 / 1 | `SEGS` · `STRING` |
| [Control Bridge](#node-34) | `ImpactControlBridge` | 3 / 0 | `*` |
| [ImpactBoolean](#node-35) | `ImpactBoolean` | 1 / 0 | `BOOLEAN` |
| [ImpactCompare](#node-36) | `ImpactCompare` | 3 / 0 | `BOOLEAN` |
| [ImpactConditionalBranch](#node-37) | `ImpactConditionalBranch` | 3 / 0 | `*` |
| [ImpactConditionalBranchSelMode](#node-38) | `ImpactConditionalBranchSelMode` | 1 / 2 | `*` |
| [ImpactConditionalStopIteration](#node-39) | `ImpactConditionalStopIteration` | 1 / 0 | Output node |
| [ImpactConvertDataType](#node-40) | `ImpactConvertDataType` | 1 / 0 | `STRING` · `FLOAT` · `INT` … |

<a name="node-31"></a>

### Simple Detector for Video (SEGS)

Workflow ID `ImpactSimpleDetectorSEGS_for_AD` · Menu `ImpactPack/Detector`

![Simple Detector for Video (SEGS) · wiring diagram](../docs-cn/art/node-031.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `bbox_detector` | `BBOX_DETECTOR` | — |
| Required | `image_frames` | `IMAGE` | Image batch |
| Required | `bbox_threshold` | `FLOAT` | 0.0 to 1.0 |
| Required | `bbox_dilation` | `INT` | -255 to 255 |
| Required | `crop_factor` | `FLOAT` | 1.0 to 100 |
| Required | `drop_size` | `INT` | 1 to 16384 |
| Required | `sub_threshold` | `FLOAT` | 0.0 to 1.0 |
| Required | `sub_dilation` | `INT` | -255 to 255 |
| Required | `sub_bbox_expansion` | `INT` | 0 to 1000 |
| Required | `sam_mask_hint_threshold` | `FLOAT` | 0.0 to 1.0 |
| Optional | `masking_mode` | `COMBO` | Dropdown |
| Optional | `segs_pivot` | `COMBO` | Dropdown |
| Optional | `sam_model_opt` | `SAM_MODEL` | — |
| Optional | `segm_detector_opt` | `SEGM_DETECTOR` | — |
| Output 1 | `SEGS` | `SEGS` | — |

<a name="node-32"></a>

### HF Transformers Classifier Provider

Workflow ID `ImpactHFTransformersClassifierProvider` · Menu `ImpactPack/HuggingFace`

![HF Transformers Classifier Provider · wiring diagram](../docs-cn/art/node-032.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `preset_repo_id` | `COMBO` | Dropdown |
| Required | `manual_repo_id` | `STRING` | Text |
| Required | `device_mode` | `COMBO` | Dropdown |
| Output 1 | `TRANSFORMERS_CLASSIFIER` | `TRANSFORMERS_CLASSIFIER` | — |

<a name="node-33"></a>

### SEGS Classify

Workflow ID `ImpactSEGSClassify` · Menu `ImpactPack/HuggingFace`

![SEGS Classify · wiring diagram](../docs-cn/art/node-033.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `classifier` | `TRANSFORMERS_CLASSIFIER` | — |
| Required | `segs` | `SEGS` | — |
| Required | `preset_expr` | `COMBO` | Dropdown |
| Required | `manual_expr` | `STRING` | Text |
| Optional | `ref_image_opt` | `IMAGE` | Image batch |
| Output 1 | `filtered_SEGS` | `SEGS` | — |
| Output 2 | `remained_SEGS` | `SEGS` | — |
| Output 3 | `detected_labels` | `STRING` | List |

<a name="node-34"></a>

### Control Bridge

Workflow ID `ImpactControlBridge` · Menu `ImpactPack/Logic`

![Control Bridge · wiring diagram](../docs-cn/art/node-034.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `value` | `*` | Wildcard |
| Required | `mode` | `BOOLEAN` | Boolean |
| Required | `behavior` | `COMBO` | Dropdown |
| Output 1 | `value` | `*` | Wildcard |

This node can serve as a workflow output.

<a name="node-35"></a>

### ImpactBoolean

Workflow ID `ImpactBoolean` · Menu `ImpactPack/Logic`

![ImpactBoolean · wiring diagram](../docs-cn/art/node-035.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `value` | `BOOLEAN` | Boolean |
| Output 1 | `BOOLEAN` | `BOOLEAN` | Boolean |

<a name="node-36"></a>

### ImpactCompare

Workflow ID `ImpactCompare` · Menu `ImpactPack/Logic`

![ImpactCompare · wiring diagram](../docs-cn/art/node-036.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `cmp` | `COMBO` | Dropdown |
| Required | `a` | `*` | Wildcard |
| Required | `b` | `*` | Wildcard |
| Output 1 | `BOOLEAN` | `BOOLEAN` | Boolean |

<a name="node-37"></a>

### ImpactConditionalBranch

Workflow ID `ImpactConditionalBranch` · Menu `ImpactPack/Logic`

![ImpactConditionalBranch · wiring diagram](../docs-cn/art/node-037.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `cond` | `BOOLEAN` | Boolean |
| Required | `tt_value` | `*` | Wildcard |
| Required | `ff_value` | `*` | Wildcard |
| Output 1 | `*` | `*` | Wildcard |

<a name="node-38"></a>

### ImpactConditionalBranchSelMode

Workflow ID `ImpactConditionalBranchSelMode` · Menu `ImpactPack/Logic`

![ImpactConditionalBranchSelMode · wiring diagram](../docs-cn/art/node-038.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `cond` | `BOOLEAN` | Boolean |
| Optional | `tt_value` | `*` | Wildcard |
| Optional | `ff_value` | `*` | Wildcard |
| Output 1 | `*` | `*` | Wildcard |

<a name="node-39"></a>

### ImpactConditionalStopIteration

Workflow ID `ImpactConditionalStopIteration` · Menu `ImpactPack/Logic`

![ImpactConditionalStopIteration · wiring diagram](../docs-cn/art/node-039.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `cond` | `BOOLEAN` | Connected input |

This node can serve as a workflow output.

<a name="node-40"></a>

### ImpactConvertDataType

Workflow ID `ImpactConvertDataType` · Menu `ImpactPack/Logic`

![ImpactConvertDataType · wiring diagram](../docs-cn/art/node-040.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `value` | `*` | Wildcard |
| Output 1 | `STRING` | `STRING` | Text |
| Output 2 | `FLOAT` | `FLOAT` | Float |
| Output 3 | `INT` | `INT` | Integer |
| Output 4 | `BOOLEAN` | `BOOLEAN` | Boolean |

[Node index](nodes.md) · [Previous](ports-03.md) · [Next](ports-05.md)
