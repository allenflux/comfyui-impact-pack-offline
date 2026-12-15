# Impact Pack · Node reference

[Node index](nodes.md) · [Previous](ports-17.md) · [Next](ports-19.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [SEGS Filter (label)](#node-171) | `ImpactSEGSLabelFilter` | 3 / 0 | `SEGS` |
| [SEGS Filter (non max suppression)](#node-172) | `ImpactSEGSNMSFilter` | 2 / 0 | `SEGS` |
| [SEGS Filter (ordered)](#node-173) | `ImpactSEGSOrderedFilter` | 5 / 0 | `SEGS` |
| [SEGS Filter (range)](#node-174) | `ImpactSEGSRangeFilter` | 5 / 0 | `SEGS` |
| [SEGS Merge](#node-175) | `ImpactSEGSMerge` | 1 / 0 | `SEGS` |
| [SEGS to Mask Batch](#node-176) | `ImpactSEGSToMaskBatch` | 1 / 0 | `MASK` |
| [SEGS to Mask List](#node-177) | `ImpactSEGSToMaskList` | 1 / 0 | `MASK` |
| [SEGSLabelFilterDetailerHookProvider](#node-178) | `SEGSLabelFilterDetailerHookProvider` | 3 / 0 | `DETAILER_HOOK` |
| [SEGSOrderedFilterDetailerHookProvider](#node-179) | `SEGSOrderedFilterDetailerHookProvider` | 4 / 0 | `DETAILER_HOOK` |
| [SEGSPreview](#node-180) | `SEGSPreview` | 3 / 1 | `IMAGE` |

<a name="node-171"></a>

### SEGS Filter (label)

Workflow ID `ImpactSEGSLabelFilter` · Menu `ImpactPack/Util`

![SEGS Filter (label) · wiring diagram](../docs-cn/art/node-171.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `segs` | `SEGS` | — |
| Required | `preset` | `COMBO` | Dropdown |
| Required | `labels` | `STRING` | Text |
| Output 1 | `filtered_SEGS` | `SEGS` | — |
| Output 2 | `remained_SEGS` | `SEGS` | — |

<a name="node-172"></a>

### SEGS Filter (non max suppression)

Workflow ID `ImpactSEGSNMSFilter` · Menu `ImpactPack/Util`

![SEGS Filter (non max suppression) · wiring diagram](../docs-cn/art/node-172.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `segs` | `SEGS` | — |
| Required | `iou_threshold` | `FLOAT` | 0.0 to 1.0 |
| Output 1 | `filtered_SEGS` | `SEGS` | — |

<a name="node-173"></a>

### SEGS Filter (ordered)

Workflow ID `ImpactSEGSOrderedFilter` · Menu `ImpactPack/Util`

![SEGS Filter (ordered) · wiring diagram](../docs-cn/art/node-173.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `segs` | `SEGS` | — |
| Required | `target` | `COMBO` | Dropdown |
| Required | `order` | `BOOLEAN` | Boolean |
| Required | `take_start` | `INT` | Integer |
| Required | `take_count` | `INT` | Integer |
| Output 1 | `filtered_SEGS` | `SEGS` | — |
| Output 2 | `remained_SEGS` | `SEGS` | — |

<a name="node-174"></a>

### SEGS Filter (range)

Workflow ID `ImpactSEGSRangeFilter` · Menu `ImpactPack/Util`

![SEGS Filter (range) · wiring diagram](../docs-cn/art/node-174.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `segs` | `SEGS` | — |
| Required | `target` | `COMBO` | Dropdown |
| Required | `mode` | `BOOLEAN` | Boolean |
| Required | `min_value` | `INT` | Integer |
| Required | `max_value` | `INT` | Integer |
| Output 1 | `filtered_SEGS` | `SEGS` | — |
| Output 2 | `remained_SEGS` | `SEGS` | — |

<a name="node-175"></a>

### SEGS Merge

Workflow ID `ImpactSEGSMerge` · Menu `ImpactPack/Util`

![SEGS Merge · wiring diagram](../docs-cn/art/node-175.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `segs` | `SEGS` | — |
| Output 1 | `SEGS` | `SEGS` | — |

<a name="node-176"></a>

### SEGS to Mask Batch

Workflow ID `ImpactSEGSToMaskBatch` · Menu `ImpactPack/Util`

![SEGS to Mask Batch · wiring diagram](../docs-cn/art/node-176.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `segs` | `SEGS` | — |
| Output 1 | `MASK` | `MASK` | Mask |

<a name="node-177"></a>

### SEGS to Mask List

Workflow ID `ImpactSEGSToMaskList` · Menu `ImpactPack/Util`

![SEGS to Mask List · wiring diagram](../docs-cn/art/node-177.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `segs` | `SEGS` | — |
| Output 1 | `MASK` | `MASK` | List |

<a name="node-178"></a>

### SEGSLabelFilterDetailerHookProvider

Workflow ID `SEGSLabelFilterDetailerHookProvider` · Menu `ImpactPack/Util`

![SEGSLabelFilterDetailerHookProvider · wiring diagram](../docs-cn/art/node-178.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `segs` | `SEGS` | — |
| Required | `preset` | `COMBO` | Dropdown |
| Required | `labels` | `STRING` | Text |
| Output 1 | `DETAILER_HOOK` | `DETAILER_HOOK` | — |

<a name="node-179"></a>

### SEGSOrderedFilterDetailerHookProvider

Workflow ID `SEGSOrderedFilterDetailerHookProvider` · Menu `ImpactPack/Util`

![SEGSOrderedFilterDetailerHookProvider · wiring diagram](../docs-cn/art/node-179.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `target` | `COMBO` | Dropdown |
| Required | `order` | `BOOLEAN` | Boolean |
| Required | `take_start` | `INT` | Integer |
| Required | `take_count` | `INT` | Integer |
| Output 1 | `DETAILER_HOOK` | `DETAILER_HOOK` | — |

<a name="node-180"></a>

### SEGSPreview

Workflow ID `SEGSPreview` · Menu `ImpactPack/Util`

![SEGSPreview · wiring diagram](../docs-cn/art/node-180.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `segs` | `SEGS` | — |
| Required | `alpha_mode` | `BOOLEAN` | Boolean |
| Required | `min_alpha` | `FLOAT` | 0.0 to 1.0 |
| Optional | `fallback_image_opt` | `IMAGE` | Image batch |
| Output 1 | `IMAGE` | `IMAGE` | List |

This node can serve as a workflow output.

[Node index](nodes.md) · [Previous](ports-17.md) · [Next](ports-19.md)
