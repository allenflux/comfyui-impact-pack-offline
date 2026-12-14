# Impact Pack · 接线图册

[返回节点索引](../README.md#catalog)　·　[上一页](ports-03.md)　·　[下一页](ports-05.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [Simple Detector for Video (SEGS)](#node-31) | `ImpactSimpleDetectorSEGS_for_AD` | 10 / 4 | `SEGS` |
| [HF Transformers Classifier Provider](#node-32) | `ImpactHFTransformersClassifierProvider` | 3 / 0 | `TRANSFORMERS_CLASSIFIER` |
| [SEGS Classify](#node-33) | `ImpactSEGSClassify` | 4 / 1 | `SEGS` · `STRING` |
| [Control Bridge](#node-34) | `ImpactControlBridge` | 3 / 0 | `*` |
| [ImpactBoolean](#node-35) | `ImpactBoolean` | 1 / 0 | `BOOLEAN` |
| [ImpactCompare](#node-36) | `ImpactCompare` | 3 / 0 | `BOOLEAN` |
| [ImpactConditionalBranch](#node-37) | `ImpactConditionalBranch` | 3 / 0 | `*` |
| [ImpactConditionalBranchSelMode](#node-38) | `ImpactConditionalBranchSelMode` | 1 / 2 | `*` |
| [ImpactConditionalStopIteration](#node-39) | `ImpactConditionalStopIteration` | 1 / 0 | 执行终点 |
| [ImpactConvertDataType](#node-40) | `ImpactConvertDataType` | 1 / 0 | `STRING` · `FLOAT` · `INT` … |

<a name="node-31"></a>

### Simple Detector for Video (SEGS)

工作流标识 `ImpactSimpleDetectorSEGS_for_AD`　·　菜单 `ImpactPack/Detector`

![Simple Detector for Video (SEGS) · 接线图](art/node-031.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `bbox_detector` | `BBOX_DETECTOR` | — |
| 必填 | `image_frames` | `IMAGE` | 图像批次 |
| 必填 | `bbox_threshold` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `bbox_dilation` | `INT` | -255 ～ 255 |
| 必填 | `crop_factor` | `FLOAT` | 1.0 ～ 100 |
| 必填 | `drop_size` | `INT` | 1 ～ 16384 |
| 必填 | `sub_threshold` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `sub_dilation` | `INT` | -255 ～ 255 |
| 必填 | `sub_bbox_expansion` | `INT` | 0 ～ 1000 |
| 必填 | `sam_mask_hint_threshold` | `FLOAT` | 0.0 ～ 1.0 |
| 可选 | `masking_mode` | `COMBO` | 下拉选项 |
| 可选 | `segs_pivot` | `COMBO` | 下拉选项 |
| 可选 | `sam_model_opt` | `SAM_MODEL` | — |
| 可选 | `segm_detector_opt` | `SEGM_DETECTOR` | — |
| 输出 1 | `SEGS` | `SEGS` | — |

<a name="node-32"></a>

### HF Transformers Classifier Provider

工作流标识 `ImpactHFTransformersClassifierProvider`　·　菜单 `ImpactPack/HuggingFace`

![HF Transformers Classifier Provider · 接线图](art/node-032.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `preset_repo_id` | `COMBO` | 下拉选项 |
| 必填 | `manual_repo_id` | `STRING` | 文本 |
| 必填 | `device_mode` | `COMBO` | 下拉选项 |
| 输出 1 | `TRANSFORMERS_CLASSIFIER` | `TRANSFORMERS_CLASSIFIER` | — |

<a name="node-33"></a>

### SEGS Classify

工作流标识 `ImpactSEGSClassify`　·　菜单 `ImpactPack/HuggingFace`

![SEGS Classify · 接线图](art/node-033.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `classifier` | `TRANSFORMERS_CLASSIFIER` | — |
| 必填 | `segs` | `SEGS` | — |
| 必填 | `preset_expr` | `COMBO` | 下拉选项 |
| 必填 | `manual_expr` | `STRING` | 文本 |
| 可选 | `ref_image_opt` | `IMAGE` | 图像批次 |
| 输出 1 | `filtered_SEGS` | `SEGS` | — |
| 输出 2 | `remained_SEGS` | `SEGS` | — |
| 输出 3 | `detected_labels` | `STRING` | 列表 |

<a name="node-34"></a>

### Control Bridge

工作流标识 `ImpactControlBridge`　·　菜单 `ImpactPack/Logic`

![Control Bridge · 接线图](art/node-034.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `value` | `*` | 通配类型 |
| 必填 | `mode` | `BOOLEAN` | 布尔值 |
| 必填 | `behavior` | `COMBO` | 下拉选项 |
| 输出 1 | `value` | `*` | 通配类型 |

可作为工作流执行终点。

<a name="node-35"></a>

### ImpactBoolean

工作流标识 `ImpactBoolean`　·　菜单 `ImpactPack/Logic`

![ImpactBoolean · 接线图](art/node-035.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `value` | `BOOLEAN` | 布尔值 |
| 输出 1 | `BOOLEAN` | `BOOLEAN` | 布尔值 |

<a name="node-36"></a>

### ImpactCompare

工作流标识 `ImpactCompare`　·　菜单 `ImpactPack/Logic`

![ImpactCompare · 接线图](art/node-036.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `cmp` | `COMBO` | 下拉选项 |
| 必填 | `a` | `*` | 通配类型 |
| 必填 | `b` | `*` | 通配类型 |
| 输出 1 | `BOOLEAN` | `BOOLEAN` | 布尔值 |

<a name="node-37"></a>

### ImpactConditionalBranch

工作流标识 `ImpactConditionalBranch`　·　菜单 `ImpactPack/Logic`

![ImpactConditionalBranch · 接线图](art/node-037.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `cond` | `BOOLEAN` | 布尔值 |
| 必填 | `tt_value` | `*` | 通配类型 |
| 必填 | `ff_value` | `*` | 通配类型 |
| 输出 1 | `*` | `*` | 通配类型 |

<a name="node-38"></a>

### ImpactConditionalBranchSelMode

工作流标识 `ImpactConditionalBranchSelMode`　·　菜单 `ImpactPack/Logic`

![ImpactConditionalBranchSelMode · 接线图](art/node-038.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `cond` | `BOOLEAN` | 布尔值 |
| 可选 | `tt_value` | `*` | 通配类型 |
| 可选 | `ff_value` | `*` | 通配类型 |
| 输出 1 | `*` | `*` | 通配类型 |

<a name="node-39"></a>

### ImpactConditionalStopIteration

工作流标识 `ImpactConditionalStopIteration`　·　菜单 `ImpactPack/Logic`

![ImpactConditionalStopIteration · 接线图](art/node-039.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `cond` | `BOOLEAN` | 接线输入 |

可作为工作流执行终点。

<a name="node-40"></a>

### ImpactConvertDataType

工作流标识 `ImpactConvertDataType`　·　菜单 `ImpactPack/Logic`

![ImpactConvertDataType · 接线图](art/node-040.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `value` | `*` | 通配类型 |
| 输出 1 | `STRING` | `STRING` | 文本 |
| 输出 2 | `FLOAT` | `FLOAT` | 浮点数 |
| 输出 3 | `INT` | `INT` | 整数 |
| 输出 4 | `BOOLEAN` | `BOOLEAN` | 布尔值 |

[返回节点索引](../README.md#catalog)　·　[上一页](ports-03.md)　·　[下一页](ports-05.md)
