# Impact Pack · Node reference

[Node index](nodes.md) · [Previous](ports-05.md) · [Next](ports-07.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [ImpactMinMax](#node-51) | `ImpactMinMax` | 3 / 0 | `INT` |
| [Queue Trigger](#node-52) | `ImpactQueueTrigger` | 2 / 0 | `*` |
| [Queue Trigger (Countdown)](#node-53) | `ImpactQueueTriggerCountdown` | 3 / 1 | `*` · `INT` |
| [Remote Boolean (on prompt)](#node-54) | `ImpactRemoteBoolean` | 3 / 0 | Output node |
| [Remote Int (on prompt)](#node-55) | `ImpactRemoteInt` | 3 / 0 | Output node |
| [Set Mute State](#node-56) | `ImpactNodeSetMuteState` | 3 / 0 | `*` |
| [Set Widget Value](#node-57) | `ImpactSetWidgetValue` | 3 / 4 | `*` |
| [Sleep](#node-58) | `ImpactSleep` | 2 / 0 | `*` |
| [Flatten Mask Batch](#node-59) | `ImpactFlattenMask` | 1 / 0 | `MASK` |
| [Image List to Image Batch](#node-60) | `ImageListToImageBatch` | 1 / 0 | `IMAGE` |

<a name="node-51"></a>

### ImpactMinMax

Workflow ID `ImpactMinMax` · Menu `ImpactPack/Logic/_for_test`

![ImpactMinMax · wiring diagram](../docs-cn/art/node-051.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `mode` | `BOOLEAN` | Boolean |
| Required | `a` | `*` | Wildcard |
| Required | `b` | `*` | Wildcard |
| Output 1 | `INT` | `INT` | Integer |

<a name="node-52"></a>

### Queue Trigger

Workflow ID `ImpactQueueTrigger` · Menu `ImpactPack/Logic/_for_test`

![Queue Trigger · wiring diagram](../docs-cn/art/node-052.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `signal` | `*` | Wildcard |
| Required | `mode` | `BOOLEAN` | Boolean |
| Output 1 | `signal_opt` | `*` | Wildcard |

This node can serve as a workflow output.

<a name="node-53"></a>

### Queue Trigger (Countdown)

Workflow ID `ImpactQueueTriggerCountdown` · Menu `ImpactPack/Logic/_for_test`

![Queue Trigger (Countdown) · wiring diagram](../docs-cn/art/node-053.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `count` | `INT` | Integer |
| Required | `total` | `INT` | Integer |
| Required | `mode` | `BOOLEAN` | Boolean |
| Optional | `signal` | `*` | Wildcard |
| Output 1 | `signal_opt` | `*` | Wildcard |
| Output 2 | `count` | `INT` | Integer |
| Output 3 | `total` | `INT` | Integer |

This node can serve as a workflow output.

<a name="node-54"></a>

### Remote Boolean (on prompt)

Workflow ID `ImpactRemoteBoolean` · Menu `ImpactPack/Logic/_for_test`

![Remote Boolean (on prompt) · wiring diagram](../docs-cn/art/node-054.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `node_id` | `INT` | Integer |
| Required | `widget_name` | `STRING` | Text |
| Required | `value` | `BOOLEAN` | Boolean |

This node can serve as a workflow output.

<a name="node-55"></a>

### Remote Int (on prompt)

Workflow ID `ImpactRemoteInt` · Menu `ImpactPack/Logic/_for_test`

![Remote Int (on prompt) · wiring diagram](../docs-cn/art/node-055.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `node_id` | `INT` | Integer |
| Required | `widget_name` | `STRING` | Text |
| Required | `value` | `INT` | Integer |

This node can serve as a workflow output.

<a name="node-56"></a>

### Set Mute State

Workflow ID `ImpactNodeSetMuteState` · Menu `ImpactPack/Logic/_for_test`

![Set Mute State · wiring diagram](../docs-cn/art/node-056.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `signal` | `*` | Wildcard |
| Required | `node_id` | `INT` | Integer |
| Required | `set_state` | `BOOLEAN` | Boolean |
| Output 1 | `signal_opt` | `*` | Wildcard |

This node can serve as a workflow output.

<a name="node-57"></a>

### Set Widget Value

Workflow ID `ImpactSetWidgetValue` · Menu `ImpactPack/Logic/_for_test`

![Set Widget Value · wiring diagram](../docs-cn/art/node-057.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `signal` | `*` | Wildcard |
| Required | `node_id` | `INT` | Integer |
| Required | `widget_name` | `STRING` | Text |
| Optional | `boolean_value` | `BOOLEAN` | Connected input |
| Optional | `int_value` | `INT` | Connected input |
| Optional | `float_value` | `FLOAT` | Connected input |
| Optional | `string_value` | `STRING` | Connected input |
| Output 1 | `signal_opt` | `*` | Wildcard |

This node can serve as a workflow output.

<a name="node-58"></a>

### Sleep

Workflow ID `ImpactSleep` · Menu `ImpactPack/Logic/_for_test`

![Sleep · wiring diagram](../docs-cn/art/node-058.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `signal` | `*` | Wildcard |
| Required | `seconds` | `FLOAT` | 0 to 3600 |
| Output 1 | `signal_opt` | `*` | Wildcard |

This node can serve as a workflow output.

<a name="node-59"></a>

### Flatten Mask Batch

Workflow ID `ImpactFlattenMask` · Menu `ImpactPack/Operation`

![Flatten Mask Batch · wiring diagram](../docs-cn/art/node-059.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `masks` | `MASK` | Mask |
| Output 1 | `MASK` | `MASK` | Mask |

<a name="node-60"></a>

### Image List to Image Batch

Workflow ID `ImageListToImageBatch` · Menu `ImpactPack/Operation`

![Image List to Image Batch · wiring diagram](../docs-cn/art/node-060.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `images` | `IMAGE` | Image batch |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |

[Node index](nodes.md) · [Previous](ports-05.md) · [Next](ports-07.md)
