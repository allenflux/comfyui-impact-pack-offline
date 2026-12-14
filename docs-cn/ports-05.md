# Impact Pack · 接线图册

[返回节点索引](../README.md#catalog)　·　[上一页](ports-04.md)　·　[下一页](ports-06.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [ImpactFloat](#node-41) | `ImpactFloat` | 1 / 0 | `FLOAT` |
| [ImpactIfNone](#node-42) | `ImpactIfNone` | 0 / 2 | `*` · `BOOLEAN` |
| [ImpactInt](#node-43) | `ImpactInt` | 1 / 0 | `INT` |
| [ImpactLogicalOperators](#node-44) | `ImpactLogicalOperators` | 3 / 0 | `BOOLEAN` |
| [ImpactNeg](#node-45) | `ImpactNeg` | 1 / 0 | `BOOLEAN` |
| [ImpactValueReceiver](#node-46) | `ImpactValueReceiver` | 3 / 0 | `*` |
| [ImpactValueSender](#node-47) | `ImpactValueSender` | 2 / 1 | `*` |
| [SEGS isn&#x27;t Empty](#node-48) | `ImpactIsNotEmptySEGS` | 1 / 0 | `BOOLEAN` |
| [ImpactImageInfo](#node-49) | `ImpactImageInfo` | 1 / 0 | `INT` |
| [ImpactLatentInfo](#node-50) | `ImpactLatentInfo` | 1 / 0 | `INT` |

<a name="node-41"></a>

### ImpactFloat

工作流标识 `ImpactFloat`　·　菜单 `ImpactPack/Logic`

![ImpactFloat · 接线图](art/node-041.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `value` | `FLOAT` | 浮点数 |
| 输出 1 | `FLOAT` | `FLOAT` | 浮点数 |

<a name="node-42"></a>

### ImpactIfNone

工作流标识 `ImpactIfNone`　·　菜单 `ImpactPack/Logic`

![ImpactIfNone · 接线图](art/node-042.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 可选 | `signal` | `*` | 通配类型 |
| 可选 | `any_input` | `*` | 通配类型 |
| 输出 1 | `signal_opt` | `*` | 通配类型 |
| 输出 2 | `bool` | `BOOLEAN` | 布尔值 |

<a name="node-43"></a>

### ImpactInt

工作流标识 `ImpactInt`　·　菜单 `ImpactPack/Logic`

![ImpactInt · 接线图](art/node-043.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `value` | `INT` | 整数 |
| 输出 1 | `INT` | `INT` | 整数 |

<a name="node-44"></a>

### ImpactLogicalOperators

工作流标识 `ImpactLogicalOperators`　·　菜单 `ImpactPack/Logic`

![ImpactLogicalOperators · 接线图](art/node-044.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `operator` | `COMBO` | 下拉选项 |
| 必填 | `bool_a` | `BOOLEAN` | 接线输入 |
| 必填 | `bool_b` | `BOOLEAN` | 接线输入 |
| 输出 1 | `BOOLEAN` | `BOOLEAN` | 布尔值 |

<a name="node-45"></a>

### ImpactNeg

工作流标识 `ImpactNeg`　·　菜单 `ImpactPack/Logic`

![ImpactNeg · 接线图](art/node-045.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `value` | `BOOLEAN` | 接线输入 |
| 输出 1 | `BOOLEAN` | `BOOLEAN` | 布尔值 |

<a name="node-46"></a>

### ImpactValueReceiver

工作流标识 `ImpactValueReceiver`　·　菜单 `ImpactPack/Logic`

![ImpactValueReceiver · 接线图](art/node-046.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `typ` | `COMBO` | 下拉选项 |
| 必填 | `value` | `STRING` | 文本 |
| 必填 | `link_id` | `INT` | 整数 |
| 输出 1 | `*` | `*` | 通配类型 |

<a name="node-47"></a>

### ImpactValueSender

工作流标识 `ImpactValueSender`　·　菜单 `ImpactPack/Logic`

![ImpactValueSender · 接线图](art/node-047.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `value` | `*` | 通配类型 |
| 必填 | `link_id` | `INT` | 整数 |
| 可选 | `signal_opt` | `*` | 通配类型 |
| 输出 1 | `signal` | `*` | 通配类型 |

可作为工作流执行终点。

<a name="node-48"></a>

### SEGS isn&#x27;t Empty

工作流标识 `ImpactIsNotEmptySEGS`　·　菜单 `ImpactPack/Logic`

![SEGS isn't Empty · 接线图](art/node-048.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `segs` | `SEGS` | — |
| 输出 1 | `BOOLEAN` | `BOOLEAN` | 布尔值 |

<a name="node-49"></a>

### ImpactImageInfo

工作流标识 `ImpactImageInfo`　·　菜单 `ImpactPack/Logic/_for_test`

![ImpactImageInfo · 接线图](art/node-049.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `value` | `IMAGE` | 图像批次 |
| 输出 1 | `batch` | `INT` | 整数 |
| 输出 2 | `height` | `INT` | 整数 |
| 输出 3 | `width` | `INT` | 整数 |
| 输出 4 | `channel` | `INT` | 整数 |

<a name="node-50"></a>

### ImpactLatentInfo

工作流标识 `ImpactLatentInfo`　·　菜单 `ImpactPack/Logic/_for_test`

![ImpactLatentInfo · 接线图](art/node-050.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `value` | `LATENT` | 潜空间样本 |
| 输出 1 | `batch` | `INT` | 整数 |
| 输出 2 | `height` | `INT` | 整数 |
| 输出 3 | `width` | `INT` | 整数 |
| 输出 4 | `channel` | `INT` | 整数 |

[返回节点索引](../README.md#catalog)　·　[上一页](ports-04.md)　·　[下一页](ports-06.md)
