# Impact Pack · Node reference

[Node index](nodes.md) · [Previous](ports-15.md) · [Next](ports-17.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [LatentReceiver](#node-151) | `LatentReceiver` | 3 / 0 | `LATENT` |
| [LatentSender](#node-152) | `LatentSender` | 4 / 0 | Output node |
| [List Bridge](#node-153) | `ImpactListBridge` | 1 / 0 | `*` |
| [Make Image Batch](#node-154) | `ImpactMakeImageBatch` | 0 / 1 | `IMAGE` |
| [Make Image List](#node-155) | `ImpactMakeImageList` | 0 / 1 | `IMAGE` |
| [Make List (Any)](#node-156) | `ImpactMakeAnyList` | 0 / 1 | `*` |
| [Make Mask Batch](#node-157) | `ImpactMakeMaskBatch` | 0 / 1 | `MASK` |
| [Make Mask List](#node-158) | `ImpactMakeMaskList` | 1 / 0 | `MASK` |
| [Picker (SEGS)](#node-159) | `ImpactSEGSPicker` | 2 / 1 | `SEGS` |
| [Preview Bridge (Image)](#node-160) | `PreviewBridge` | 2 / 2 | `IMAGE` · `MASK` |

<a name="node-151"></a>

### LatentReceiver

Workflow ID `LatentReceiver` · Menu `ImpactPack/Util`

![LatentReceiver · wiring diagram](../docs-cn/art/node-151.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `latent` | `COMBO` | Dropdown |
| Required | `link_id` | `INT` | Integer |
| Required | `trigger_always` | `BOOLEAN` | Boolean |
| Output 1 | `LATENT` | `LATENT` | Latent samples |

<a name="node-152"></a>

### LatentSender

Workflow ID `LatentSender` · Menu `ImpactPack/Util`

![LatentSender · wiring diagram](../docs-cn/art/node-152.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `samples` | `LATENT` | Latent samples |
| Required | `filename_prefix` | `STRING` | Text |
| Required | `link_id` | `INT` | Integer |
| Required | `preview_method` | `COMBO` | Dropdown |

This node can serve as a workflow output.

<a name="node-153"></a>

### List Bridge

Workflow ID `ImpactListBridge` · Menu `ImpactPack/Util`

![List Bridge · wiring diagram](../docs-cn/art/node-153.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `list_input` | `*` | Wildcard |
| Output 1 | `list_output` | `*` | List |

<a name="node-154"></a>

### Make Image Batch

Workflow ID `ImpactMakeImageBatch` · Menu `ImpactPack/Util`

![Make Image Batch · wiring diagram](../docs-cn/art/node-154.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Optional | `image1` | `IMAGE` | Image batch |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |

<a name="node-155"></a>

### Make Image List

Workflow ID `ImpactMakeImageList` · Menu `ImpactPack/Util`

![Make Image List · wiring diagram](../docs-cn/art/node-155.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Optional | `image1` | `IMAGE` | Image batch |
| Output 1 | `IMAGE` | `IMAGE` | List |

<a name="node-156"></a>

### Make List (Any)

Workflow ID `ImpactMakeAnyList` · Menu `ImpactPack/Util`

![Make List (Any) · wiring diagram](../docs-cn/art/node-156.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Optional | `value1` | `*` | Wildcard |
| Output 1 | `*` | `*` | List |

<a name="node-157"></a>

### Make Mask Batch

Workflow ID `ImpactMakeMaskBatch` · Menu `ImpactPack/Util`

![Make Mask Batch · wiring diagram](../docs-cn/art/node-157.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Optional | `mask1` | `MASK` | Mask |
| Output 1 | `MASK` | `MASK` | Mask |

<a name="node-158"></a>

### Make Mask List

Workflow ID `ImpactMakeMaskList` · Menu `ImpactPack/Util`

![Make Mask List · wiring diagram](../docs-cn/art/node-158.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `mask1` | `MASK` | Mask |
| Output 1 | `MASK` | `MASK` | List |

<a name="node-159"></a>

### Picker (SEGS)

Workflow ID `ImpactSEGSPicker` · Menu `ImpactPack/Util`

![Picker (SEGS) · wiring diagram](../docs-cn/art/node-159.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `picks` | `STRING` | Text |
| Required | `segs` | `SEGS` | — |
| Optional | `fallback_image_opt` | `IMAGE` | Image batch |
| Output 1 | `SEGS` | `SEGS` | — |

<a name="node-160"></a>

### Preview Bridge (Image)

Workflow ID `PreviewBridge` · Menu `ImpactPack/Util`

![Preview Bridge (Image) · wiring diagram](../docs-cn/art/node-160.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `images` | `IMAGE` | Image batch |
| Required | `image` | `STRING` | Text |
| Optional | `block` | `BOOLEAN` | Boolean |
| Optional | `restore_mask` | `COMBO` | Dropdown |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |
| Output 2 | `MASK` | `MASK` | Mask |

This node can serve as a workflow output.

[Node index](nodes.md) · [Previous](ports-15.md) · [Next](ports-17.md)
