# Impact Pack · 接线图册

[返回节点索引](../README.md#catalog)　·　[上一页](ports-14.md)　·　[下一页](ports-16.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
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

工作流标识 `ImpactGaussianBlurMask`　·　菜单 `ImpactPack/Util`

![Gaussian Blur Mask · 接线图](art/node-141.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `mask` | `MASK` | 遮罩 |
| 必填 | `kernel_size` | `INT` | 0 ～ 100 |
| 必填 | `sigma` | `FLOAT` | 0.1 ～ 100.0 |
| 输出 1 | `MASK` | `MASK` | 遮罩 |

<a name="node-142"></a>

### Gaussian Blur Mask (SEGS)

工作流标识 `ImpactGaussianBlurMaskInSEGS`　·　菜单 `ImpactPack/Util`

![Gaussian Blur Mask (SEGS) · 接线图](art/node-142.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `segs` | `SEGS` | — |
| 必填 | `kernel_size` | `INT` | 0 ～ 100 |
| 必填 | `sigma` | `FLOAT` | 0.1 ～ 100.0 |
| 输出 1 | `SEGS` | `SEGS` | — |

<a name="node-143"></a>

### Image Batch to Image List

工作流标识 `ImpactImageBatchToImageList`　·　菜单 `ImpactPack/Util`

![Image Batch to Image List · 接线图](art/node-143.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 输出 1 | `IMAGE` | `IMAGE` | 列表 |

<a name="node-144"></a>

### Image Receiver

工作流标识 `ImageReceiver`　·　菜单 `ImpactPack/Util`

![Image Receiver · 接线图](art/node-144.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `COMBO` | 下拉选项 |
| 必填 | `link_id` | `INT` | 整数 |
| 必填 | `save_to_workflow` | `BOOLEAN` | 布尔值 |
| 必填 | `image_data` | `STRING` | 文本 |
| 必填 | `trigger_always` | `BOOLEAN` | 布尔值 |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |
| 输出 2 | `MASK` | `MASK` | 遮罩 |

<a name="node-145"></a>

### Image Sender

工作流标识 `ImageSender`　·　菜单 `ImpactPack/Util`

![Image Sender · 接线图](art/node-145.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `images` | `IMAGE` | 图像批次 |
| 必填 | `filename_prefix` | `STRING` | 文本 |
| 必填 | `link_id` | `INT` | 整数 |
| 输出 1 | `images` | `IMAGE` | 图像批次 |

可作为工作流执行终点。

<a name="node-146"></a>

### Impact Scheduler Adapter

工作流标识 `ImpactSchedulerAdapter`　·　菜单 `ImpactPack/Util`

![Impact Scheduler Adapter · 接线图](art/node-146.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `scheduler` | `COMBO` | 下拉选项 |
| 必填 | `extra_scheduler` | `COMBO` | 下拉选项 |
| 输出 1 | `scheduler` | `COMBO` | 下拉选项 |

<a name="node-147"></a>

### ImpactControlNetClearSEGS

工作流标识 `ImpactControlNetClearSEGS`　·　菜单 `ImpactPack/Util`

![ImpactControlNetClearSEGS · 接线图](art/node-147.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `segs` | `SEGS` | — |
| 输出 1 | `SEGS` | `SEGS` | — |

<a name="node-148"></a>

### Inversed Switch (Any)

工作流标识 `ImpactInversedSwitch`　·　菜单 `ImpactPack/Util`

![Inversed Switch (Any) · 接线图](art/node-148.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `select` | `INT` | 1 ～ 999999 |
| 必填 | `input` | `*` | 通配类型 |
| 可选 | `sel_mode` | `BOOLEAN` | 布尔值 |
| 输出 1 | `*` | `*` | 通配类型 |

<a name="node-149"></a>

### IPAdapterApply (SEGS)

工作流标识 `ImpactIPAdapterApplySEGS`　·　菜单 `ImpactPack/Util`

![IPAdapterApply (SEGS) · 接线图](art/node-149.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `segs` | `SEGS` | — |
| 必填 | `ipadapter_pipe` | `IPADAPTER_PIPE` | — |
| 必填 | `weight` | `FLOAT` | -1 ～ 3 |
| 必填 | `noise` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `weight_type` | `COMBO` | 下拉选项 |
| 必填 | `start_at` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `end_at` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `unfold_batch` | `BOOLEAN` | 布尔值 |
| 必填 | `faceid_v2` | `BOOLEAN` | 布尔值 |
| 必填 | `weight_v2` | `FLOAT` | -1 ～ 3 |
| 必填 | `context_crop_factor` | `FLOAT` | 1.0 ～ 100 |
| 必填 | `reference_image` | `IMAGE` | 图像批次 |
| 可选 | `combine_embeds` | `COMBO` | 下拉选项 |
| 可选 | `neg_image` | `IMAGE` | 图像批次 |
| 输出 1 | `SEGS` | `SEGS` | — |

<a name="node-150"></a>

### LamaRemoverDetailerHookProvider

工作流标识 `LamaRemoverDetailerHookProvider`　·　菜单 `ImpactPack/Util`

![LamaRemoverDetailerHookProvider · 接线图](art/node-150.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `mask_threshold` | `INT` | 0 ～ 255 |
| 必填 | `gaussblur_radius` | `INT` | 0 ～ 20 |
| 必填 | `skip_sampling` | `BOOLEAN` | 布尔值 |
| 输出 1 | `DETAILER_HOOK` | `DETAILER_HOOK` | — |

[返回节点索引](../README.md#catalog)　·　[上一页](ports-14.md)　·　[下一页](ports-16.md)
