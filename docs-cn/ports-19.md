# Impact Pack · 接线图册

[返回节点索引](../README.md#catalog)　·　[上一页](ports-18.md)　·　[下一页](ports-20.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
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

工作流标识 `SEGSPreviewCNet`　·　菜单 `ImpactPack/Util`

![SEGSPreview (CNET Image) · 接线图](art/node-181.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `segs` | `SEGS` | — |
| 输出 1 | `IMAGE` | `IMAGE` | 列表 |

可作为工作流执行终点。

<a name="node-182"></a>

### SEGSRangeFilterDetailerHookProvider

工作流标识 `SEGSRangeFilterDetailerHookProvider`　·　菜单 `ImpactPack/Util`

![SEGSRangeFilterDetailerHookProvider · 接线图](art/node-182.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `target` | `COMBO` | 下拉选项 |
| 必填 | `mode` | `BOOLEAN` | 布尔值 |
| 必填 | `min_value` | `INT` | 整数 |
| 必填 | `max_value` | `INT` | 整数 |
| 输出 1 | `DETAILER_HOOK` | `DETAILER_HOOK` | — |

<a name="node-183"></a>

### SEGSToImageList

工作流标识 `SEGSToImageList`　·　菜单 `ImpactPack/Util`

![SEGSToImageList · 接线图](art/node-183.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `segs` | `SEGS` | — |
| 可选 | `fallback_image_opt` | `IMAGE` | 图像批次 |
| 输出 1 | `IMAGE` | `IMAGE` | 列表 |

<a name="node-184"></a>

### Select Nth Item (Any list)

工作流标识 `ImpactSelectNthItemOfAnyList`　·　菜单 `ImpactPack/Util`

![Select Nth Item (Any list) · 接线图](art/node-184.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `any_list` | `*` | 通配类型 |
| 必填 | `index` | `INT` | 整数 |
| 输出 1 | `*` | `*` | 通配类型 |

<a name="node-185"></a>

### Set Default Image for SEGS

工作流标识 `SetDefaultImageForSEGS`　·　菜单 `ImpactPack/Util`

![Set Default Image for SEGS · 接线图](art/node-185.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `segs` | `SEGS` | — |
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `override` | `BOOLEAN` | 布尔值 |
| 输出 1 | `SEGS` | `SEGS` | — |

<a name="node-186"></a>

### String List to String

工作流标识 `StringListToString`　·　菜单 `ImpactPack/Util`

![String List to String · 接线图](art/node-186.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `join_with` | `STRING` | 文本 |
| 必填 | `string_list` | `STRING` | 接线输入 |
| 输出 1 | `STRING` | `STRING` | 文本 |

<a name="node-187"></a>

### String Selector

工作流标识 `ImpactStringSelector`　·　菜单 `ImpactPack/Util`

![String Selector · 接线图](art/node-187.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `strings` | `STRING` | 文本 |
| 必填 | `multiline` | `BOOLEAN` | 布尔值 |
| 必填 | `select` | `INT` | 整数 |
| 输出 1 | `STRING` | `STRING` | 文本 |

<a name="node-188"></a>

### Switch (Any)

工作流标识 `ImpactSwitch`　·　菜单 `ImpactPack/Util`

![Switch (Any) · 接线图](art/node-188.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `select` | `INT` | 1 ～ 999999 |
| 必填 | `sel_mode` | `BOOLEAN` | 布尔值 |
| 可选 | `input1` | `*` | 通配类型 |
| 输出 1 | `selected_value` | `*` | 通配类型 |
| 输出 2 | `selected_label` | `STRING` | 文本 |
| 输出 3 | `selected_index` | `INT` | 整数 |

<a name="node-189"></a>

### Switch (images, mask)

工作流标识 `ImageMaskSwitch`　·　菜单 `ImpactPack/Util`

![Switch (images, mask) · 接线图](art/node-189.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `select` | `INT` | 1 ～ 4 |
| 必填 | `images1` | `IMAGE` | 图像批次 |
| 可选 | `mask1_opt` | `MASK` | 遮罩 |
| 可选 | `images2_opt` | `IMAGE` | 图像批次 |
| 可选 | `mask2_opt` | `MASK` | 遮罩 |
| 可选 | `images3_opt` | `IMAGE` | 图像批次 |
| 可选 | `mask3_opt` | `MASK` | 遮罩 |
| 可选 | `images4_opt` | `IMAGE` | 图像批次 |
| 可选 | `mask4_opt` | `MASK` | 遮罩 |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |
| 输出 2 | `MASK` | `MASK` | 遮罩 |

可作为工作流执行终点。

<a name="node-190"></a>

### Switch (latent/legacy)

工作流标识 `LatentSwitch`　·　菜单 `ImpactPack/Util`

![Switch (latent/legacy) · 接线图](art/node-190.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `select` | `INT` | 1 ～ 999999 |
| 必填 | `sel_mode` | `BOOLEAN` | 布尔值 |
| 可选 | `input1` | `*` | 通配类型 |
| 输出 1 | `selected_value` | `*` | 通配类型 |
| 输出 2 | `selected_label` | `STRING` | 文本 |
| 输出 3 | `selected_index` | `INT` | 整数 |

[返回节点索引](../README.md#catalog)　·　[上一页](ports-18.md)　·　[下一页](ports-20.md)
