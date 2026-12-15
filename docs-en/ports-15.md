# Impact Pack · Node reference

[Node index](nodes.md) · [Previous](ports-14.md) · [Next](ports-16.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [Gaussian Blur Mask](#node-141) | `ImpactGaussianBlurMask` | 3 / 0 | `MASK` |
| [Gaussian Blur Mask (SEGS)](#node-142) | `ImpactGaussianBlurMaskInSEGS` | 3 / 0 | `SEGS` |
| [Image Batch to Image List](#node-143) | `ImpactImageBatchToImageList` | 1 / 0 | `IMAGE` |
| [Image Receiver](#node-144) | `ImageReceiver` | 5 / 0 | `IMAGE` · `MASK` |
| [Image Sender](#node-145) | `ImageSender` | 3 / 0 | `IMAGE` |
| [Impact Scheduler Adapter](#node-146) | `ImpactSchedulerAdapter` | 2 / 0 | `COMBO` |
| [ImpactControlNetClearSEGS](#node-147) | `ImpactControlNetClearSEGS` | 1 / 0 | `SEGS` |
| [Inversed Switch (Any)](#node-148) | `ImpactInversedSwitch` | 2 / 1 | `*` |
| [IPAdapterApply (SEGS)](#node-149) | `ImpactIPAdapterApplySEGS` | 12 / 2 | `SEGS` |
| [LamaRemoverDetailerHookProvider](#node-150) | `LamaRemoverDetailerHookProvider` | 3 / 0 | `DETAILER_HOOK` |

<a name="node-141"></a>

### Gaussian Blur Mask

Workflow ID `ImpactGaussianBlurMask` · Menu `ImpactPack/Util`

![Gaussian Blur Mask · wiring diagram](../docs-cn/art/node-141.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `mask` | `MASK` | Mask |
| Required | `kernel_size` | `INT` | 0 to 100 |
| Required | `sigma` | `FLOAT` | 0.1 to 100.0 |
| Output 1 | `MASK` | `MASK` | Mask |

<a name="node-142"></a>

### Gaussian Blur Mask (SEGS)

Workflow ID `ImpactGaussianBlurMaskInSEGS` · Menu `ImpactPack/Util`

![Gaussian Blur Mask (SEGS) · wiring diagram](../docs-cn/art/node-142.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `segs` | `SEGS` | — |
| Required | `kernel_size` | `INT` | 0 to 100 |
| Required | `sigma` | `FLOAT` | 0.1 to 100.0 |
| Output 1 | `SEGS` | `SEGS` | — |

<a name="node-143"></a>

### Image Batch to Image List

Workflow ID `ImpactImageBatchToImageList` · Menu `ImpactPack/Util`

![Image Batch to Image List · wiring diagram](../docs-cn/art/node-143.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Output 1 | `IMAGE` | `IMAGE` | List |

<a name="node-144"></a>

### Image Receiver

Workflow ID `ImageReceiver` · Menu `ImpactPack/Util`

![Image Receiver · wiring diagram](../docs-cn/art/node-144.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `COMBO` | Dropdown |
| Required | `link_id` | `INT` | Integer |
| Required | `save_to_workflow` | `BOOLEAN` | Boolean |
| Required | `image_data` | `STRING` | Text |
| Required | `trigger_always` | `BOOLEAN` | Boolean |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |
| Output 2 | `MASK` | `MASK` | Mask |

<a name="node-145"></a>

### Image Sender

Workflow ID `ImageSender` · Menu `ImpactPack/Util`

![Image Sender · wiring diagram](../docs-cn/art/node-145.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `images` | `IMAGE` | Image batch |
| Required | `filename_prefix` | `STRING` | Text |
| Required | `link_id` | `INT` | Integer |
| Output 1 | `images` | `IMAGE` | Image batch |

This node can serve as a workflow output.

<a name="node-146"></a>

### Impact Scheduler Adapter

Workflow ID `ImpactSchedulerAdapter` · Menu `ImpactPack/Util`

![Impact Scheduler Adapter · wiring diagram](../docs-cn/art/node-146.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `scheduler` | `COMBO` | Dropdown |
| Required | `extra_scheduler` | `COMBO` | Dropdown |
| Output 1 | `scheduler` | `COMBO` | Dropdown |

<a name="node-147"></a>

### ImpactControlNetClearSEGS

Workflow ID `ImpactControlNetClearSEGS` · Menu `ImpactPack/Util`

![ImpactControlNetClearSEGS · wiring diagram](../docs-cn/art/node-147.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `segs` | `SEGS` | — |
| Output 1 | `SEGS` | `SEGS` | — |

<a name="node-148"></a>

### Inversed Switch (Any)

Workflow ID `ImpactInversedSwitch` · Menu `ImpactPack/Util`

![Inversed Switch (Any) · wiring diagram](../docs-cn/art/node-148.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `select` | `INT` | 1 to 999999 |
| Required | `input` | `*` | Wildcard |
| Optional | `sel_mode` | `BOOLEAN` | Boolean |
| Output 1 | `*` | `*` | Wildcard |

<a name="node-149"></a>

### IPAdapterApply (SEGS)

Workflow ID `ImpactIPAdapterApplySEGS` · Menu `ImpactPack/Util`

![IPAdapterApply (SEGS) · wiring diagram](../docs-cn/art/node-149.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `segs` | `SEGS` | — |
| Required | `ipadapter_pipe` | `IPADAPTER_PIPE` | — |
| Required | `weight` | `FLOAT` | -1 to 3 |
| Required | `noise` | `FLOAT` | 0.0 to 1.0 |
| Required | `weight_type` | `COMBO` | Dropdown |
| Required | `start_at` | `FLOAT` | 0.0 to 1.0 |
| Required | `end_at` | `FLOAT` | 0.0 to 1.0 |
| Required | `unfold_batch` | `BOOLEAN` | Boolean |
| Required | `faceid_v2` | `BOOLEAN` | Boolean |
| Required | `weight_v2` | `FLOAT` | -1 to 3 |
| Required | `context_crop_factor` | `FLOAT` | 1.0 to 100 |
| Required | `reference_image` | `IMAGE` | Image batch |
| Optional | `combine_embeds` | `COMBO` | Dropdown |
| Optional | `neg_image` | `IMAGE` | Image batch |
| Output 1 | `SEGS` | `SEGS` | — |

<a name="node-150"></a>

### LamaRemoverDetailerHookProvider

Workflow ID `LamaRemoverDetailerHookProvider` · Menu `ImpactPack/Util`

![LamaRemoverDetailerHookProvider · wiring diagram](../docs-cn/art/node-150.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `mask_threshold` | `INT` | 0 to 255 |
| Required | `gaussblur_radius` | `INT` | 0 to 20 |
| Required | `skip_sampling` | `BOOLEAN` | Boolean |
| Output 1 | `DETAILER_HOOK` | `DETAILER_HOOK` | — |

[Node index](nodes.md) · [Previous](ports-14.md) · [Next](ports-16.md)
