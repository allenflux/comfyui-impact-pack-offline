# Impact Pack · Node reference

[Node index](nodes.md) · [Previous](ports-18.md) · [Next](ports-20.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [SEGSPreview (CNET Image)](#node-181) | `SEGSPreviewCNet` | 1 / 0 | `IMAGE` |
| [SEGSRangeFilterDetailerHookProvider](#node-182) | `SEGSRangeFilterDetailerHookProvider` | 4 / 0 | `DETAILER_HOOK` |
| [SEGSToImageList](#node-183) | `SEGSToImageList` | 1 / 1 | `IMAGE` |
| [Select Nth Item (Any list)](#node-184) | `ImpactSelectNthItemOfAnyList` | 2 / 0 | `*` |
| [Set Default Image for SEGS](#node-185) | `SetDefaultImageForSEGS` | 3 / 0 | `SEGS` |
| [String List to String](#node-186) | `StringListToString` | 2 / 0 | `STRING` |
| [String Selector](#node-187) | `ImpactStringSelector` | 3 / 0 | `STRING` |
| [Switch (Any)](#node-188) | `ImpactSwitch` | 2 / 1 | `*` · `STRING` · `INT` |
| [Switch (images, mask)](#node-189) | `ImageMaskSwitch` | 2 / 7 | `IMAGE` · `MASK` |
| [Switch (latent/legacy)](#node-190) | `LatentSwitch` | 2 / 1 | `*` · `STRING` · `INT` |

<a name="node-181"></a>

### SEGSPreview (CNET Image)

Workflow ID `SEGSPreviewCNet` · Menu `ImpactPack/Util`

![SEGSPreview (CNET Image) · wiring diagram](../docs-cn/art/node-181.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `segs` | `SEGS` | — |
| Output 1 | `IMAGE` | `IMAGE` | List |

This node can serve as a workflow output.

<a name="node-182"></a>

### SEGSRangeFilterDetailerHookProvider

Workflow ID `SEGSRangeFilterDetailerHookProvider` · Menu `ImpactPack/Util`

![SEGSRangeFilterDetailerHookProvider · wiring diagram](../docs-cn/art/node-182.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `target` | `COMBO` | Dropdown |
| Required | `mode` | `BOOLEAN` | Boolean |
| Required | `min_value` | `INT` | Integer |
| Required | `max_value` | `INT` | Integer |
| Output 1 | `DETAILER_HOOK` | `DETAILER_HOOK` | — |

<a name="node-183"></a>

### SEGSToImageList

Workflow ID `SEGSToImageList` · Menu `ImpactPack/Util`

![SEGSToImageList · wiring diagram](../docs-cn/art/node-183.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `segs` | `SEGS` | — |
| Optional | `fallback_image_opt` | `IMAGE` | Image batch |
| Output 1 | `IMAGE` | `IMAGE` | List |

<a name="node-184"></a>

### Select Nth Item (Any list)

Workflow ID `ImpactSelectNthItemOfAnyList` · Menu `ImpactPack/Util`

![Select Nth Item (Any list) · wiring diagram](../docs-cn/art/node-184.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `any_list` | `*` | Wildcard |
| Required | `index` | `INT` | Integer |
| Output 1 | `*` | `*` | Wildcard |

<a name="node-185"></a>

### Set Default Image for SEGS

Workflow ID `SetDefaultImageForSEGS` · Menu `ImpactPack/Util`

![Set Default Image for SEGS · wiring diagram](../docs-cn/art/node-185.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `segs` | `SEGS` | — |
| Required | `image` | `IMAGE` | Image batch |
| Required | `override` | `BOOLEAN` | Boolean |
| Output 1 | `SEGS` | `SEGS` | — |

<a name="node-186"></a>

### String List to String

Workflow ID `StringListToString` · Menu `ImpactPack/Util`

![String List to String · wiring diagram](../docs-cn/art/node-186.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `join_with` | `STRING` | Text |
| Required | `string_list` | `STRING` | Connected input |
| Output 1 | `STRING` | `STRING` | Text |

<a name="node-187"></a>

### String Selector

Workflow ID `ImpactStringSelector` · Menu `ImpactPack/Util`

![String Selector · wiring diagram](../docs-cn/art/node-187.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `strings` | `STRING` | Text |
| Required | `multiline` | `BOOLEAN` | Boolean |
| Required | `select` | `INT` | Integer |
| Output 1 | `STRING` | `STRING` | Text |

<a name="node-188"></a>

### Switch (Any)

Workflow ID `ImpactSwitch` · Menu `ImpactPack/Util`

![Switch (Any) · wiring diagram](../docs-cn/art/node-188.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `select` | `INT` | 1 to 999999 |
| Required | `sel_mode` | `BOOLEAN` | Boolean |
| Optional | `input1` | `*` | Wildcard |
| Output 1 | `selected_value` | `*` | Wildcard |
| Output 2 | `selected_label` | `STRING` | Text |
| Output 3 | `selected_index` | `INT` | Integer |

<a name="node-189"></a>

### Switch (images, mask)

Workflow ID `ImageMaskSwitch` · Menu `ImpactPack/Util`

![Switch (images, mask) · wiring diagram](../docs-cn/art/node-189.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `select` | `INT` | 1 to 4 |
| Required | `images1` | `IMAGE` | Image batch |
| Optional | `mask1_opt` | `MASK` | Mask |
| Optional | `images2_opt` | `IMAGE` | Image batch |
| Optional | `mask2_opt` | `MASK` | Mask |
| Optional | `images3_opt` | `IMAGE` | Image batch |
| Optional | `mask3_opt` | `MASK` | Mask |
| Optional | `images4_opt` | `IMAGE` | Image batch |
| Optional | `mask4_opt` | `MASK` | Mask |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |
| Output 2 | `MASK` | `MASK` | Mask |

This node can serve as a workflow output.

<a name="node-190"></a>

### Switch (latent/legacy)

Workflow ID `LatentSwitch` · Menu `ImpactPack/Util`

![Switch (latent/legacy) · wiring diagram](../docs-cn/art/node-190.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `select` | `INT` | 1 to 999999 |
| Required | `sel_mode` | `BOOLEAN` | Boolean |
| Optional | `input1` | `*` | Wildcard |
| Output 1 | `selected_value` | `*` | Wildcard |
| Output 2 | `selected_label` | `STRING` | Text |
| Output 3 | `selected_index` | `INT` | Integer |

[Node index](nodes.md) · [Previous](ports-18.md) · [Next](ports-20.md)
