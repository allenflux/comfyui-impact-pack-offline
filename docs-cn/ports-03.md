# Impact Pack · 接线图册

[返回节点索引](../README.md#catalog)　·　[上一页](ports-02.md)　·　[下一页](ports-04.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [BBOX Detector (combined)](#node-21) | `BboxDetectorCombined_v2` | 4 / 0 | `MASK` |
| [BBOX Detector (SEGS)](#node-22) | `BboxDetectorSEGS` | 7 / 1 | `SEGS` |
| [ONNX Detector (SEGS/legacy) - use BBOXDetector](#node-23) | `ONNXDetectorSEGS` | 7 / 1 | `SEGS` |
| [SAM2 Video Detector (SEGS)](#node-24) | `ImpactSAM2VideoDetectorSEGS` | 7 / 0 | `SEGS` |
| [SAMDetector (combined)](#node-25) | `SAMDetectorCombined` | 9 / 0 | `MASK` |
| [SAMDetector (segmented)](#node-26) | `SAMDetectorSegmented` | 9 / 0 | `MASK` |
| [SEGM Detector (combined)](#node-27) | `SegmDetectorCombined_v2` | 4 / 0 | `MASK` |
| [SEGM Detector (SEGS)](#node-28) | `SegmDetectorSEGS` | 7 / 1 | `SEGS` |
| [Simple Detector (SEGS)](#node-29) | `ImpactSimpleDetectorSEGS` | 10 / 3 | `SEGS` |
| [Simple Detector (SEGS/pipe)](#node-30) | `ImpactSimpleDetectorSEGSPipe` | 10 / 1 | `SEGS` |

<a name="node-21"></a>

### BBOX Detector (combined)

工作流标识 `BboxDetectorCombined_v2`　·　菜单 `ImpactPack/Detector`

![BBOX Detector (combined) · 接线图](art/node-021.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `bbox_detector` | `BBOX_DETECTOR` | — |
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `threshold` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `dilation` | `INT` | -512 ～ 512 |
| 输出 1 | `MASK` | `MASK` | 遮罩 |

<a name="node-22"></a>

### BBOX Detector (SEGS)

工作流标识 `BboxDetectorSEGS`　·　菜单 `ImpactPack/Detector`

![BBOX Detector (SEGS) · 接线图](art/node-022.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `bbox_detector` | `BBOX_DETECTOR` | — |
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `threshold` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `dilation` | `INT` | -512 ～ 512 |
| 必填 | `crop_factor` | `FLOAT` | 1.0 ～ 100 |
| 必填 | `drop_size` | `INT` | 1 ～ 16384 |
| 必填 | `labels` | `STRING` | 文本 |
| 可选 | `detailer_hook` | `DETAILER_HOOK` | — |
| 输出 1 | `SEGS` | `SEGS` | — |

<a name="node-23"></a>

### ONNX Detector (SEGS/legacy) - use BBOXDetector

工作流标识 `ONNXDetectorSEGS`　·　菜单 `ImpactPack/Detector`

![ONNX Detector (SEGS/legacy) - use BBOXDetector · 接线图](art/node-023.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `bbox_detector` | `BBOX_DETECTOR` | — |
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `threshold` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `dilation` | `INT` | -512 ～ 512 |
| 必填 | `crop_factor` | `FLOAT` | 1.0 ～ 100 |
| 必填 | `drop_size` | `INT` | 1 ～ 16384 |
| 必填 | `labels` | `STRING` | 文本 |
| 可选 | `detailer_hook` | `DETAILER_HOOK` | — |
| 输出 1 | `SEGS` | `SEGS` | — |

<a name="node-24"></a>

### SAM2 Video Detector (SEGS)

工作流标识 `ImpactSAM2VideoDetectorSEGS`　·　菜单 `ImpactPack/Detector`

![SAM2 Video Detector (SEGS) · 接线图](art/node-024.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image_frames` | `IMAGE` | 图像批次 |
| 必填 | `bbox_detector` | `BBOX_DETECTOR` | — |
| 必填 | `sam2_model` | `SAM_MODEL` | — |
| 必填 | `bbox_threshold` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `sam2_threshold` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `crop_factor` | `FLOAT` | 1.0 ～ 100 |
| 必填 | `drop_size` | `INT` | 1 ～ 16384 |
| 输出 1 | `SEGS` | `SEGS` | — |

<a name="node-25"></a>

### SAMDetector (combined)

工作流标识 `SAMDetectorCombined`　·　菜单 `ImpactPack/Detector`

![SAMDetector (combined) · 接线图](art/node-025.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `sam_model` | `SAM_MODEL` | — |
| 必填 | `segs` | `SEGS` | — |
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `detection_hint` | `COMBO` | 下拉选项 |
| 必填 | `dilation` | `INT` | -512 ～ 512 |
| 必填 | `threshold` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `bbox_expansion` | `INT` | 0 ～ 1000 |
| 必填 | `mask_hint_threshold` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `mask_hint_use_negative` | `COMBO` | 下拉选项 |
| 输出 1 | `MASK` | `MASK` | 遮罩 |

<a name="node-26"></a>

### SAMDetector (segmented)

工作流标识 `SAMDetectorSegmented`　·　菜单 `ImpactPack/Detector`

![SAMDetector (segmented) · 接线图](art/node-026.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `sam_model` | `SAM_MODEL` | — |
| 必填 | `segs` | `SEGS` | — |
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `detection_hint` | `COMBO` | 下拉选项 |
| 必填 | `dilation` | `INT` | -512 ～ 512 |
| 必填 | `threshold` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `bbox_expansion` | `INT` | 0 ～ 1000 |
| 必填 | `mask_hint_threshold` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `mask_hint_use_negative` | `COMBO` | 下拉选项 |
| 输出 1 | `combined_mask` | `MASK` | 遮罩 |
| 输出 2 | `batch_masks` | `MASK` | 遮罩 |

<a name="node-27"></a>

### SEGM Detector (combined)

工作流标识 `SegmDetectorCombined_v2`　·　菜单 `ImpactPack/Detector`

![SEGM Detector (combined) · 接线图](art/node-027.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `segm_detector` | `SEGM_DETECTOR` | — |
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `threshold` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `dilation` | `INT` | -512 ～ 512 |
| 输出 1 | `MASK` | `MASK` | 遮罩 |

<a name="node-28"></a>

### SEGM Detector (SEGS)

工作流标识 `SegmDetectorSEGS`　·　菜单 `ImpactPack/Detector`

![SEGM Detector (SEGS) · 接线图](art/node-028.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `segm_detector` | `SEGM_DETECTOR` | — |
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `threshold` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `dilation` | `INT` | -512 ～ 512 |
| 必填 | `crop_factor` | `FLOAT` | 1.0 ～ 100 |
| 必填 | `drop_size` | `INT` | 1 ～ 16384 |
| 必填 | `labels` | `STRING` | 文本 |
| 可选 | `detailer_hook` | `DETAILER_HOOK` | — |
| 输出 1 | `SEGS` | `SEGS` | — |

<a name="node-29"></a>

### Simple Detector (SEGS)

工作流标识 `ImpactSimpleDetectorSEGS`　·　菜单 `ImpactPack/Detector`

![Simple Detector (SEGS) · 接线图](art/node-029.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `bbox_detector` | `BBOX_DETECTOR` | — |
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `bbox_threshold` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `bbox_dilation` | `INT` | -512 ～ 512 |
| 必填 | `crop_factor` | `FLOAT` | 1.0 ～ 100 |
| 必填 | `drop_size` | `INT` | 1 ～ 16384 |
| 必填 | `sub_threshold` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `sub_dilation` | `INT` | -512 ～ 512 |
| 必填 | `sub_bbox_expansion` | `INT` | 0 ～ 1000 |
| 必填 | `sam_mask_hint_threshold` | `FLOAT` | 0.0 ～ 1.0 |
| 可选 | `post_dilation` | `INT` | -512 ～ 512 |
| 可选 | `sam_model_opt` | `SAM_MODEL` | — |
| 可选 | `segm_detector_opt` | `SEGM_DETECTOR` | — |
| 输出 1 | `SEGS` | `SEGS` | — |

<a name="node-30"></a>

### Simple Detector (SEGS/pipe)

工作流标识 `ImpactSimpleDetectorSEGSPipe`　·　菜单 `ImpactPack/Detector`

![Simple Detector (SEGS/pipe) · 接线图](art/node-030.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `detailer_pipe` | `DETAILER_PIPE` | — |
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `bbox_threshold` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `bbox_dilation` | `INT` | -512 ～ 512 |
| 必填 | `crop_factor` | `FLOAT` | 1.0 ～ 100 |
| 必填 | `drop_size` | `INT` | 1 ～ 16384 |
| 必填 | `sub_threshold` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `sub_dilation` | `INT` | -512 ～ 512 |
| 必填 | `sub_bbox_expansion` | `INT` | 0 ～ 1000 |
| 必填 | `sam_mask_hint_threshold` | `FLOAT` | 0.0 ～ 1.0 |
| 可选 | `post_dilation` | `INT` | -512 ～ 512 |
| 输出 1 | `SEGS` | `SEGS` | — |

[返回节点索引](../README.md#catalog)　·　[上一页](ports-02.md)　·　[下一页](ports-04.md)
