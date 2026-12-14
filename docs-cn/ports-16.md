# Impact Pack · 接线图册

[返回节点索引](../README.md#catalog)　·　[上一页](ports-15.md)　·　[下一页](ports-17.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [LatentReceiver](#node-151) | `LatentReceiver` | 3 / 0 | `LATENT` |
| [LatentSender](#node-152) | `LatentSender` | 4 / 0 | 执行终点 |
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

工作流标识 `LatentReceiver`　·　菜单 `ImpactPack/Util`

![LatentReceiver · 接线图](art/node-151.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `latent` | `COMBO` | 下拉选项 |
| 必填 | `link_id` | `INT` | 整数 |
| 必填 | `trigger_always` | `BOOLEAN` | 布尔值 |
| 输出 1 | `LATENT` | `LATENT` | 潜空间样本 |

<a name="node-152"></a>

### LatentSender

工作流标识 `LatentSender`　·　菜单 `ImpactPack/Util`

![LatentSender · 接线图](art/node-152.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `samples` | `LATENT` | 潜空间样本 |
| 必填 | `filename_prefix` | `STRING` | 文本 |
| 必填 | `link_id` | `INT` | 整数 |
| 必填 | `preview_method` | `COMBO` | 下拉选项 |

可作为工作流执行终点。

<a name="node-153"></a>

### List Bridge

工作流标识 `ImpactListBridge`　·　菜单 `ImpactPack/Util`

![List Bridge · 接线图](art/node-153.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `list_input` | `*` | 通配类型 |
| 输出 1 | `list_output` | `*` | 列表 |

<a name="node-154"></a>

### Make Image Batch

工作流标识 `ImpactMakeImageBatch`　·　菜单 `ImpactPack/Util`

![Make Image Batch · 接线图](art/node-154.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 可选 | `image1` | `IMAGE` | 图像批次 |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |

<a name="node-155"></a>

### Make Image List

工作流标识 `ImpactMakeImageList`　·　菜单 `ImpactPack/Util`

![Make Image List · 接线图](art/node-155.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 可选 | `image1` | `IMAGE` | 图像批次 |
| 输出 1 | `IMAGE` | `IMAGE` | 列表 |

<a name="node-156"></a>

### Make List (Any)

工作流标识 `ImpactMakeAnyList`　·　菜单 `ImpactPack/Util`

![Make List (Any) · 接线图](art/node-156.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 可选 | `value1` | `*` | 通配类型 |
| 输出 1 | `*` | `*` | 列表 |

<a name="node-157"></a>

### Make Mask Batch

工作流标识 `ImpactMakeMaskBatch`　·　菜单 `ImpactPack/Util`

![Make Mask Batch · 接线图](art/node-157.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 可选 | `mask1` | `MASK` | 遮罩 |
| 输出 1 | `MASK` | `MASK` | 遮罩 |

<a name="node-158"></a>

### Make Mask List

工作流标识 `ImpactMakeMaskList`　·　菜单 `ImpactPack/Util`

![Make Mask List · 接线图](art/node-158.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `mask1` | `MASK` | 遮罩 |
| 输出 1 | `MASK` | `MASK` | 列表 |

<a name="node-159"></a>

### Picker (SEGS)

工作流标识 `ImpactSEGSPicker`　·　菜单 `ImpactPack/Util`

![Picker (SEGS) · 接线图](art/node-159.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `picks` | `STRING` | 文本 |
| 必填 | `segs` | `SEGS` | — |
| 可选 | `fallback_image_opt` | `IMAGE` | 图像批次 |
| 输出 1 | `SEGS` | `SEGS` | — |

<a name="node-160"></a>

### Preview Bridge (Image)

工作流标识 `PreviewBridge`　·　菜单 `ImpactPack/Util`

![Preview Bridge (Image) · 接线图](art/node-160.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `images` | `IMAGE` | 图像批次 |
| 必填 | `image` | `STRING` | 文本 |
| 可选 | `block` | `BOOLEAN` | 布尔值 |
| 可选 | `restore_mask` | `COMBO` | 下拉选项 |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |
| 输出 2 | `MASK` | `MASK` | 遮罩 |

可作为工作流执行终点。

[返回节点索引](../README.md#catalog)　·　[上一页](ports-15.md)　·　[下一页](ports-17.md)
