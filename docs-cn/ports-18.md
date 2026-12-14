# Impact Pack · 接线图册

[返回节点索引](../README.md#catalog)　·　[上一页](ports-17.md)　·　[下一页](ports-19.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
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

工作流标识 `ImpactSEGSLabelFilter`　·　菜单 `ImpactPack/Util`

![SEGS Filter (label) · 接线图](art/node-171.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `segs` | `SEGS` | — |
| 必填 | `preset` | `COMBO` | 下拉选项 |
| 必填 | `labels` | `STRING` | 文本 |
| 输出 1 | `filtered_SEGS` | `SEGS` | — |
| 输出 2 | `remained_SEGS` | `SEGS` | — |

<a name="node-172"></a>

### SEGS Filter (non max suppression)

工作流标识 `ImpactSEGSNMSFilter`　·　菜单 `ImpactPack/Util`

![SEGS Filter (non max suppression) · 接线图](art/node-172.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `segs` | `SEGS` | — |
| 必填 | `iou_threshold` | `FLOAT` | 0.0 ～ 1.0 |
| 输出 1 | `filtered_SEGS` | `SEGS` | — |

<a name="node-173"></a>

### SEGS Filter (ordered)

工作流标识 `ImpactSEGSOrderedFilter`　·　菜单 `ImpactPack/Util`

![SEGS Filter (ordered) · 接线图](art/node-173.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `segs` | `SEGS` | — |
| 必填 | `target` | `COMBO` | 下拉选项 |
| 必填 | `order` | `BOOLEAN` | 布尔值 |
| 必填 | `take_start` | `INT` | 整数 |
| 必填 | `take_count` | `INT` | 整数 |
| 输出 1 | `filtered_SEGS` | `SEGS` | — |
| 输出 2 | `remained_SEGS` | `SEGS` | — |

<a name="node-174"></a>

### SEGS Filter (range)

工作流标识 `ImpactSEGSRangeFilter`　·　菜单 `ImpactPack/Util`

![SEGS Filter (range) · 接线图](art/node-174.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `segs` | `SEGS` | — |
| 必填 | `target` | `COMBO` | 下拉选项 |
| 必填 | `mode` | `BOOLEAN` | 布尔值 |
| 必填 | `min_value` | `INT` | 整数 |
| 必填 | `max_value` | `INT` | 整数 |
| 输出 1 | `filtered_SEGS` | `SEGS` | — |
| 输出 2 | `remained_SEGS` | `SEGS` | — |

<a name="node-175"></a>

### SEGS Merge

工作流标识 `ImpactSEGSMerge`　·　菜单 `ImpactPack/Util`

![SEGS Merge · 接线图](art/node-175.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `segs` | `SEGS` | — |
| 输出 1 | `SEGS` | `SEGS` | — |

<a name="node-176"></a>

### SEGS to Mask Batch

工作流标识 `ImpactSEGSToMaskBatch`　·　菜单 `ImpactPack/Util`

![SEGS to Mask Batch · 接线图](art/node-176.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `segs` | `SEGS` | — |
| 输出 1 | `MASK` | `MASK` | 遮罩 |

<a name="node-177"></a>

### SEGS to Mask List

工作流标识 `ImpactSEGSToMaskList`　·　菜单 `ImpactPack/Util`

![SEGS to Mask List · 接线图](art/node-177.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `segs` | `SEGS` | — |
| 输出 1 | `MASK` | `MASK` | 列表 |

<a name="node-178"></a>

### SEGSLabelFilterDetailerHookProvider

工作流标识 `SEGSLabelFilterDetailerHookProvider`　·　菜单 `ImpactPack/Util`

![SEGSLabelFilterDetailerHookProvider · 接线图](art/node-178.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `segs` | `SEGS` | — |
| 必填 | `preset` | `COMBO` | 下拉选项 |
| 必填 | `labels` | `STRING` | 文本 |
| 输出 1 | `DETAILER_HOOK` | `DETAILER_HOOK` | — |

<a name="node-179"></a>

### SEGSOrderedFilterDetailerHookProvider

工作流标识 `SEGSOrderedFilterDetailerHookProvider`　·　菜单 `ImpactPack/Util`

![SEGSOrderedFilterDetailerHookProvider · 接线图](art/node-179.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `target` | `COMBO` | 下拉选项 |
| 必填 | `order` | `BOOLEAN` | 布尔值 |
| 必填 | `take_start` | `INT` | 整数 |
| 必填 | `take_count` | `INT` | 整数 |
| 输出 1 | `DETAILER_HOOK` | `DETAILER_HOOK` | — |

<a name="node-180"></a>

### SEGSPreview

工作流标识 `SEGSPreview`　·　菜单 `ImpactPack/Util`

![SEGSPreview · 接线图](art/node-180.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `segs` | `SEGS` | — |
| 必填 | `alpha_mode` | `BOOLEAN` | 布尔值 |
| 必填 | `min_alpha` | `FLOAT` | 0.0 ～ 1.0 |
| 可选 | `fallback_image_opt` | `IMAGE` | 图像批次 |
| 输出 1 | `IMAGE` | `IMAGE` | 列表 |

可作为工作流执行终点。

[返回节点索引](../README.md#catalog)　·　[上一页](ports-17.md)　·　[下一页](ports-19.md)
