# Impact Pack · Node reference

[Node index](nodes.md) · [Previous](ports-04.md) · [Next](ports-06.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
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

Workflow ID `ImpactFloat` · Menu `ImpactPack/Logic`

![ImpactFloat · wiring diagram](../docs-cn/art/node-041.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `value` | `FLOAT` | Float |
| Output 1 | `FLOAT` | `FLOAT` | Float |

<a name="node-42"></a>

### ImpactIfNone

Workflow ID `ImpactIfNone` · Menu `ImpactPack/Logic`

![ImpactIfNone · wiring diagram](../docs-cn/art/node-042.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Optional | `signal` | `*` | Wildcard |
| Optional | `any_input` | `*` | Wildcard |
| Output 1 | `signal_opt` | `*` | Wildcard |
| Output 2 | `bool` | `BOOLEAN` | Boolean |

<a name="node-43"></a>

### ImpactInt

Workflow ID `ImpactInt` · Menu `ImpactPack/Logic`

![ImpactInt · wiring diagram](../docs-cn/art/node-043.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `value` | `INT` | Integer |
| Output 1 | `INT` | `INT` | Integer |

<a name="node-44"></a>

### ImpactLogicalOperators

Workflow ID `ImpactLogicalOperators` · Menu `ImpactPack/Logic`

![ImpactLogicalOperators · wiring diagram](../docs-cn/art/node-044.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `operator` | `COMBO` | Dropdown |
| Required | `bool_a` | `BOOLEAN` | Connected input |
| Required | `bool_b` | `BOOLEAN` | Connected input |
| Output 1 | `BOOLEAN` | `BOOLEAN` | Boolean |

<a name="node-45"></a>

### ImpactNeg

Workflow ID `ImpactNeg` · Menu `ImpactPack/Logic`

![ImpactNeg · wiring diagram](../docs-cn/art/node-045.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `value` | `BOOLEAN` | Connected input |
| Output 1 | `BOOLEAN` | `BOOLEAN` | Boolean |

<a name="node-46"></a>

### ImpactValueReceiver

Workflow ID `ImpactValueReceiver` · Menu `ImpactPack/Logic`

![ImpactValueReceiver · wiring diagram](../docs-cn/art/node-046.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `typ` | `COMBO` | Dropdown |
| Required | `value` | `STRING` | Text |
| Required | `link_id` | `INT` | Integer |
| Output 1 | `*` | `*` | Wildcard |

<a name="node-47"></a>

### ImpactValueSender

Workflow ID `ImpactValueSender` · Menu `ImpactPack/Logic`

![ImpactValueSender · wiring diagram](../docs-cn/art/node-047.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `value` | `*` | Wildcard |
| Required | `link_id` | `INT` | Integer |
| Optional | `signal_opt` | `*` | Wildcard |
| Output 1 | `signal` | `*` | Wildcard |

This node can serve as a workflow output.

<a name="node-48"></a>

### SEGS isn&#x27;t Empty

Workflow ID `ImpactIsNotEmptySEGS` · Menu `ImpactPack/Logic`

![SEGS isn't Empty · wiring diagram](../docs-cn/art/node-048.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `segs` | `SEGS` | — |
| Output 1 | `BOOLEAN` | `BOOLEAN` | Boolean |

<a name="node-49"></a>

### ImpactImageInfo

Workflow ID `ImpactImageInfo` · Menu `ImpactPack/Logic/_for_test`

![ImpactImageInfo · wiring diagram](../docs-cn/art/node-049.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `value` | `IMAGE` | Image batch |
| Output 1 | `batch` | `INT` | Integer |
| Output 2 | `height` | `INT` | Integer |
| Output 3 | `width` | `INT` | Integer |
| Output 4 | `channel` | `INT` | Integer |

<a name="node-50"></a>

### ImpactLatentInfo

Workflow ID `ImpactLatentInfo` · Menu `ImpactPack/Logic/_for_test`

![ImpactLatentInfo · wiring diagram](../docs-cn/art/node-050.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `value` | `LATENT` | Latent samples |
| Output 1 | `batch` | `INT` | Integer |
| Output 2 | `height` | `INT` | Integer |
| Output 3 | `width` | `INT` | Integer |
| Output 4 | `channel` | `INT` | Integer |

[Node index](nodes.md) · [Previous](ports-04.md) · [Next](ports-06.md)
