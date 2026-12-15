# Impact Pack · Node reference

[Node index](nodes.md) · [Previous](ports-02.md) · [Next](ports-04.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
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

Workflow ID `BboxDetectorCombined_v2` · Menu `ImpactPack/Detector`

![BBOX Detector (combined) · wiring diagram](../docs-cn/art/node-021.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `bbox_detector` | `BBOX_DETECTOR` | — |
| Required | `image` | `IMAGE` | Image batch |
| Required | `threshold` | `FLOAT` | 0.0 to 1.0 |
| Required | `dilation` | `INT` | -512 to 512 |
| Output 1 | `MASK` | `MASK` | Mask |

<a name="node-22"></a>

### BBOX Detector (SEGS)

Workflow ID `BboxDetectorSEGS` · Menu `ImpactPack/Detector`

![BBOX Detector (SEGS) · wiring diagram](../docs-cn/art/node-022.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `bbox_detector` | `BBOX_DETECTOR` | — |
| Required | `image` | `IMAGE` | Image batch |
| Required | `threshold` | `FLOAT` | 0.0 to 1.0 |
| Required | `dilation` | `INT` | -512 to 512 |
| Required | `crop_factor` | `FLOAT` | 1.0 to 100 |
| Required | `drop_size` | `INT` | 1 to 16384 |
| Required | `labels` | `STRING` | Text |
| Optional | `detailer_hook` | `DETAILER_HOOK` | — |
| Output 1 | `SEGS` | `SEGS` | — |

<a name="node-23"></a>

### ONNX Detector (SEGS/legacy) - use BBOXDetector

Workflow ID `ONNXDetectorSEGS` · Menu `ImpactPack/Detector`

![ONNX Detector (SEGS/legacy) - use BBOXDetector · wiring diagram](../docs-cn/art/node-023.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `bbox_detector` | `BBOX_DETECTOR` | — |
| Required | `image` | `IMAGE` | Image batch |
| Required | `threshold` | `FLOAT` | 0.0 to 1.0 |
| Required | `dilation` | `INT` | -512 to 512 |
| Required | `crop_factor` | `FLOAT` | 1.0 to 100 |
| Required | `drop_size` | `INT` | 1 to 16384 |
| Required | `labels` | `STRING` | Text |
| Optional | `detailer_hook` | `DETAILER_HOOK` | — |
| Output 1 | `SEGS` | `SEGS` | — |

<a name="node-24"></a>

### SAM2 Video Detector (SEGS)

Workflow ID `ImpactSAM2VideoDetectorSEGS` · Menu `ImpactPack/Detector`

![SAM2 Video Detector (SEGS) · wiring diagram](../docs-cn/art/node-024.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image_frames` | `IMAGE` | Image batch |
| Required | `bbox_detector` | `BBOX_DETECTOR` | — |
| Required | `sam2_model` | `SAM_MODEL` | — |
| Required | `bbox_threshold` | `FLOAT` | 0.0 to 1.0 |
| Required | `sam2_threshold` | `FLOAT` | 0.0 to 1.0 |
| Required | `crop_factor` | `FLOAT` | 1.0 to 100 |
| Required | `drop_size` | `INT` | 1 to 16384 |
| Output 1 | `SEGS` | `SEGS` | — |

<a name="node-25"></a>

### SAMDetector (combined)

Workflow ID `SAMDetectorCombined` · Menu `ImpactPack/Detector`

![SAMDetector (combined) · wiring diagram](../docs-cn/art/node-025.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `sam_model` | `SAM_MODEL` | — |
| Required | `segs` | `SEGS` | — |
| Required | `image` | `IMAGE` | Image batch |
| Required | `detection_hint` | `COMBO` | Dropdown |
| Required | `dilation` | `INT` | -512 to 512 |
| Required | `threshold` | `FLOAT` | 0.0 to 1.0 |
| Required | `bbox_expansion` | `INT` | 0 to 1000 |
| Required | `mask_hint_threshold` | `FLOAT` | 0.0 to 1.0 |
| Required | `mask_hint_use_negative` | `COMBO` | Dropdown |
| Output 1 | `MASK` | `MASK` | Mask |

<a name="node-26"></a>

### SAMDetector (segmented)

Workflow ID `SAMDetectorSegmented` · Menu `ImpactPack/Detector`

![SAMDetector (segmented) · wiring diagram](../docs-cn/art/node-026.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `sam_model` | `SAM_MODEL` | — |
| Required | `segs` | `SEGS` | — |
| Required | `image` | `IMAGE` | Image batch |
| Required | `detection_hint` | `COMBO` | Dropdown |
| Required | `dilation` | `INT` | -512 to 512 |
| Required | `threshold` | `FLOAT` | 0.0 to 1.0 |
| Required | `bbox_expansion` | `INT` | 0 to 1000 |
| Required | `mask_hint_threshold` | `FLOAT` | 0.0 to 1.0 |
| Required | `mask_hint_use_negative` | `COMBO` | Dropdown |
| Output 1 | `combined_mask` | `MASK` | Mask |
| Output 2 | `batch_masks` | `MASK` | Mask |

<a name="node-27"></a>

### SEGM Detector (combined)

Workflow ID `SegmDetectorCombined_v2` · Menu `ImpactPack/Detector`

![SEGM Detector (combined) · wiring diagram](../docs-cn/art/node-027.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `segm_detector` | `SEGM_DETECTOR` | — |
| Required | `image` | `IMAGE` | Image batch |
| Required | `threshold` | `FLOAT` | 0.0 to 1.0 |
| Required | `dilation` | `INT` | -512 to 512 |
| Output 1 | `MASK` | `MASK` | Mask |

<a name="node-28"></a>

### SEGM Detector (SEGS)

Workflow ID `SegmDetectorSEGS` · Menu `ImpactPack/Detector`

![SEGM Detector (SEGS) · wiring diagram](../docs-cn/art/node-028.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `segm_detector` | `SEGM_DETECTOR` | — |
| Required | `image` | `IMAGE` | Image batch |
| Required | `threshold` | `FLOAT` | 0.0 to 1.0 |
| Required | `dilation` | `INT` | -512 to 512 |
| Required | `crop_factor` | `FLOAT` | 1.0 to 100 |
| Required | `drop_size` | `INT` | 1 to 16384 |
| Required | `labels` | `STRING` | Text |
| Optional | `detailer_hook` | `DETAILER_HOOK` | — |
| Output 1 | `SEGS` | `SEGS` | — |

<a name="node-29"></a>

### Simple Detector (SEGS)

Workflow ID `ImpactSimpleDetectorSEGS` · Menu `ImpactPack/Detector`

![Simple Detector (SEGS) · wiring diagram](../docs-cn/art/node-029.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `bbox_detector` | `BBOX_DETECTOR` | — |
| Required | `image` | `IMAGE` | Image batch |
| Required | `bbox_threshold` | `FLOAT` | 0.0 to 1.0 |
| Required | `bbox_dilation` | `INT` | -512 to 512 |
| Required | `crop_factor` | `FLOAT` | 1.0 to 100 |
| Required | `drop_size` | `INT` | 1 to 16384 |
| Required | `sub_threshold` | `FLOAT` | 0.0 to 1.0 |
| Required | `sub_dilation` | `INT` | -512 to 512 |
| Required | `sub_bbox_expansion` | `INT` | 0 to 1000 |
| Required | `sam_mask_hint_threshold` | `FLOAT` | 0.0 to 1.0 |
| Optional | `post_dilation` | `INT` | -512 to 512 |
| Optional | `sam_model_opt` | `SAM_MODEL` | — |
| Optional | `segm_detector_opt` | `SEGM_DETECTOR` | — |
| Output 1 | `SEGS` | `SEGS` | — |

<a name="node-30"></a>

### Simple Detector (SEGS/pipe)

Workflow ID `ImpactSimpleDetectorSEGSPipe` · Menu `ImpactPack/Detector`

![Simple Detector (SEGS/pipe) · wiring diagram](../docs-cn/art/node-030.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `detailer_pipe` | `DETAILER_PIPE` | — |
| Required | `image` | `IMAGE` | Image batch |
| Required | `bbox_threshold` | `FLOAT` | 0.0 to 1.0 |
| Required | `bbox_dilation` | `INT` | -512 to 512 |
| Required | `crop_factor` | `FLOAT` | 1.0 to 100 |
| Required | `drop_size` | `INT` | 1 to 16384 |
| Required | `sub_threshold` | `FLOAT` | 0.0 to 1.0 |
| Required | `sub_dilation` | `INT` | -512 to 512 |
| Required | `sub_bbox_expansion` | `INT` | 0 to 1000 |
| Required | `sam_mask_hint_threshold` | `FLOAT` | 0.0 to 1.0 |
| Optional | `post_dilation` | `INT` | -512 to 512 |
| Output 1 | `SEGS` | `SEGS` | — |

[Node index](nodes.md) · [Previous](ports-02.md) · [Next](ports-04.md)
