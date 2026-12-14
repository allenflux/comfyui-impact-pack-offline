# ComfyUI-Impact-Pack · 接线图册

[返回节点索引](../README.md#catalog)　·　[上一页](ports-05.md)　·　[下一页](ports-07.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [ImpactMinMax](#node-51) | `ImpactMinMax` | 3 / 0 | `INT` |
| [Queue Trigger](#node-52) | `ImpactQueueTrigger` | 2 / 0 | `*` |
| [Queue Trigger (Countdown)](#node-53) | `ImpactQueueTriggerCountdown` | 3 / 1 | `*` · `INT` |
| [Remote Boolean (on prompt)](#node-54) | `ImpactRemoteBoolean` | 3 / 0 | 执行终点 |
| [Remote Int (on prompt)](#node-55) | `ImpactRemoteInt` | 3 / 0 | 执行终点 |
| [Set Mute State](#node-56) | `ImpactNodeSetMuteState` | 3 / 0 | `*` |
| [Set Widget Value](#node-57) | `ImpactSetWidgetValue` | 3 / 4 | `*` |
| [Sleep](#node-58) | `ImpactSleep` | 2 / 0 | `*` |
| [Flatten Mask Batch](#node-59) | `ImpactFlattenMask` | 1 / 0 | `MASK` |
| [Image List to Image Batch](#node-60) | `ImageListToImageBatch` | 1 / 0 | `IMAGE` |

<a name="node-51"></a>

### ImpactMinMax

工作流标识 `ImpactMinMax`　·　菜单 `ImpactPack/Logic/_for_test`

```mermaid
flowchart LR
    N["ImpactMinMax"]
    A["mode · BOOLEAN<br/>a · *<br/>b · *"] -->|必填| N
    N -->|输出| Z["INT"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `mode` | `BOOLEAN` | 布尔值 |
| 必填 | `a` | `*` | 通配类型 |
| 必填 | `b` | `*` | 通配类型 |
| 输出 1 | `INT` | `INT` | 整数 |

<a name="node-52"></a>

### Queue Trigger

工作流标识 `ImpactQueueTrigger`　·　菜单 `ImpactPack/Logic/_for_test`

```mermaid
flowchart LR
    N["Queue Trigger"]
    A["signal · *<br/>mode · BOOLEAN"] -->|必填| N
    N -->|输出| Z["signal_opt · *"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `signal` | `*` | 通配类型 |
| 必填 | `mode` | `BOOLEAN` | 布尔值 |
| 输出 1 | `signal_opt` | `*` | 通配类型 |

可作为工作流执行终点。

<a name="node-53"></a>

### Queue Trigger (Countdown)

工作流标识 `ImpactQueueTriggerCountdown`　·　菜单 `ImpactPack/Logic/_for_test`

```mermaid
flowchart LR
    N["Queue Trigger (Countdown)"]
    A["count · INT<br/>total · INT<br/>mode · BOOLEAN"] -->|必填| N
    B["signal · *"] -->|可选| N
    N -->|输出| Z["signal_opt · *<br/>count · INT<br/>total · INT"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `count` | `INT` | 整数 |
| 必填 | `total` | `INT` | 整数 |
| 必填 | `mode` | `BOOLEAN` | 布尔值 |
| 可选 | `signal` | `*` | 通配类型 |
| 输出 1 | `signal_opt` | `*` | 通配类型 |
| 输出 2 | `count` | `INT` | 整数 |
| 输出 3 | `total` | `INT` | 整数 |

可作为工作流执行终点。

<a name="node-54"></a>

### Remote Boolean (on prompt)

工作流标识 `ImpactRemoteBoolean`　·　菜单 `ImpactPack/Logic/_for_test`

```mermaid
flowchart LR
    N["Remote Boolean (on prompt)"]
    A["node_id · INT<br/>widget_name · STRING<br/>value · BOOLEAN"] -->|必填| N
    N --> Z["执行终点"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `node_id` | `INT` | 整数 |
| 必填 | `widget_name` | `STRING` | 文本 |
| 必填 | `value` | `BOOLEAN` | 布尔值 |

可作为工作流执行终点。

<a name="node-55"></a>

### Remote Int (on prompt)

工作流标识 `ImpactRemoteInt`　·　菜单 `ImpactPack/Logic/_for_test`

```mermaid
flowchart LR
    N["Remote Int (on prompt)"]
    A["node_id · INT<br/>widget_name · STRING<br/>value · INT"] -->|必填| N
    N --> Z["执行终点"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `node_id` | `INT` | 整数 |
| 必填 | `widget_name` | `STRING` | 文本 |
| 必填 | `value` | `INT` | 整数 |

可作为工作流执行终点。

<a name="node-56"></a>

### Set Mute State

工作流标识 `ImpactNodeSetMuteState`　·　菜单 `ImpactPack/Logic/_for_test`

```mermaid
flowchart LR
    N["Set Mute State"]
    A["signal · *<br/>node_id · INT<br/>set_state · BOOLEAN"] -->|必填| N
    N -->|输出| Z["signal_opt · *"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `signal` | `*` | 通配类型 |
| 必填 | `node_id` | `INT` | 整数 |
| 必填 | `set_state` | `BOOLEAN` | 布尔值 |
| 输出 1 | `signal_opt` | `*` | 通配类型 |

可作为工作流执行终点。

<a name="node-57"></a>

### Set Widget Value

工作流标识 `ImpactSetWidgetValue`　·　菜单 `ImpactPack/Logic/_for_test`

```mermaid
flowchart LR
    N["Set Widget Value"]
    A["signal · *<br/>node_id · INT<br/>widget_name · STRING"] -->|必填| N
    B["boolean_value · BOOLEAN<br/>int_value · INT<br/>float_value · FLOAT<br/>string_value · STRING"] -->|可选| N
    N -->|输出| Z["signal_opt · *"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `signal` | `*` | 通配类型 |
| 必填 | `node_id` | `INT` | 整数 |
| 必填 | `widget_name` | `STRING` | 文本 |
| 可选 | `boolean_value` | `BOOLEAN` | 接线输入 |
| 可选 | `int_value` | `INT` | 接线输入 |
| 可选 | `float_value` | `FLOAT` | 接线输入 |
| 可选 | `string_value` | `STRING` | 接线输入 |
| 输出 1 | `signal_opt` | `*` | 通配类型 |

可作为工作流执行终点。

<a name="node-58"></a>

### Sleep

工作流标识 `ImpactSleep`　·　菜单 `ImpactPack/Logic/_for_test`

```mermaid
flowchart LR
    N["Sleep"]
    A["signal · *<br/>seconds · FLOAT"] -->|必填| N
    N -->|输出| Z["signal_opt · *"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `signal` | `*` | 通配类型 |
| 必填 | `seconds` | `FLOAT` | 0 ～ 3600 |
| 输出 1 | `signal_opt` | `*` | 通配类型 |

可作为工作流执行终点。

<a name="node-59"></a>

### Flatten Mask Batch

工作流标识 `ImpactFlattenMask`　·　菜单 `ImpactPack/Operation`

```mermaid
flowchart LR
    N["Flatten Mask Batch"]
    A["masks · MASK"] -->|必填| N
    N -->|输出| Z["MASK"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `masks` | `MASK` | 遮罩 |
| 输出 1 | `MASK` | `MASK` | 遮罩 |

<a name="node-60"></a>

### Image List to Image Batch

工作流标识 `ImageListToImageBatch`　·　菜单 `ImpactPack/Operation`

```mermaid
flowchart LR
    N["Image List to Image Batch"]
    A["images · IMAGE"] -->|必填| N
    N -->|输出| Z["IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `images` | `IMAGE` | 图像批次 |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |

[返回节点索引](../README.md#catalog)　·　[上一页](ports-05.md)　·　[下一页](ports-07.md)
