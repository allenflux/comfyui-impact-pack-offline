# Impact Pack · 接线图册

[返回节点索引](../README.md#catalog)　·　[上一页](ports-16.md)　·　[下一页](ports-18.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [Preview Bridge (Latent)](#node-161) | `PreviewBridgeLatent` | 3 / 3 | `LATENT` · `MASK` |
| [PreviewDetailerHookProvider](#node-162) | `PreviewDetailerHookProvider` | 1 / 0 | `DETAILER_HOOK` · `UPSCALER_HOOK` |
| [Reencode Latent](#node-163) | `ReencodeLatent` | 5 / 1 | `LATENT` |
| [Reencode Latent (pipe)](#node-164) | `ReencodeLatentPipe` | 4 / 0 | `LATENT` |
| [Remove Image from SEGS](#node-165) | `RemoveImageFromSEGS` | 1 / 0 | `SEGS` |
| [Remove Noise Mask](#node-166) | `RemoveNoiseMask` | 1 / 0 | `LATENT` |
| [ScaleBy BBOX (SEG\_ELT)](#node-167) | `ImpactScaleBy_BBOX_SEG_ELT` | 2 / 0 | `SEG_ELT` |
| [SEGS Assign (label)](#node-168) | `ImpactSEGSLabelAssign` | 2 / 0 | `SEGS` |
| [SEGS Concat](#node-169) | `ImpactSEGSConcat` | 1 / 0 | `SEGS` |
| [SEGS Filter (intersection)](#node-170) | `ImpactSEGSIntersectionFilter` | 3 / 0 | `SEGS` |

<a name="node-161"></a>

### Preview Bridge (Latent)

工作流标识 `PreviewBridgeLatent`　·　菜单 `ImpactPack/Util`

![Preview Bridge (Latent) · 接线图](art/node-161.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `latent` | `LATENT` | 潜空间样本 |
| 必填 | `image` | `STRING` | 文本 |
| 必填 | `preview_method` | `COMBO` | 下拉选项 |
| 可选 | `vae_opt` | `VAE` | 图像编解码器 |
| 可选 | `block` | `BOOLEAN` | 布尔值 |
| 可选 | `restore_mask` | `COMBO` | 下拉选项 |
| 输出 1 | `LATENT` | `LATENT` | 潜空间样本 |
| 输出 2 | `MASK` | `MASK` | 遮罩 |

可作为工作流执行终点。

<a name="node-162"></a>

### PreviewDetailerHookProvider

工作流标识 `PreviewDetailerHookProvider`　·　菜单 `ImpactPack/Util`

![PreviewDetailerHookProvider · 接线图](art/node-162.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `quality` | `INT` | 20 ～ 100 |
| 输出 1 | `DETAILER_HOOK` | `DETAILER_HOOK` | — |
| 输出 2 | `UPSCALER_HOOK` | `UPSCALER_HOOK` | — |

<a name="node-163"></a>

### Reencode Latent

工作流标识 `ReencodeLatent`　·　菜单 `ImpactPack/Util`

![Reencode Latent · 接线图](art/node-163.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `samples` | `LATENT` | 潜空间样本 |
| 必填 | `tile_mode` | `COMBO` | 下拉选项 |
| 必填 | `input_vae` | `VAE` | 图像编解码器 |
| 必填 | `output_vae` | `VAE` | 图像编解码器 |
| 必填 | `tile_size` | `INT` | 320 ～ 4096 |
| 可选 | `overlap` | `INT` | 0 ～ 4096 |
| 输出 1 | `LATENT` | `LATENT` | 潜空间样本 |

<a name="node-164"></a>

### Reencode Latent (pipe)

工作流标识 `ReencodeLatentPipe`　·　菜单 `ImpactPack/Util`

![Reencode Latent (pipe) · 接线图](art/node-164.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `samples` | `LATENT` | 潜空间样本 |
| 必填 | `tile_mode` | `COMBO` | 下拉选项 |
| 必填 | `input_basic_pipe` | `BASIC_PIPE` | — |
| 必填 | `output_basic_pipe` | `BASIC_PIPE` | — |
| 输出 1 | `LATENT` | `LATENT` | 潜空间样本 |

<a name="node-165"></a>

### Remove Image from SEGS

工作流标识 `RemoveImageFromSEGS`　·　菜单 `ImpactPack/Util`

![Remove Image from SEGS · 接线图](art/node-165.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `segs` | `SEGS` | — |
| 输出 1 | `SEGS` | `SEGS` | — |

<a name="node-166"></a>

### Remove Noise Mask

工作流标识 `RemoveNoiseMask`　·　菜单 `ImpactPack/Util`

![Remove Noise Mask · 接线图](art/node-166.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `samples` | `LATENT` | 潜空间样本 |
| 输出 1 | `LATENT` | `LATENT` | 潜空间样本 |

<a name="node-167"></a>

### ScaleBy BBOX (SEG\_ELT)

工作流标识 `ImpactScaleBy_BBOX_SEG_ELT`　·　菜单 `ImpactPack/Util`

![ScaleBy BBOX (SEG_ELT) · 接线图](art/node-167.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `seg` | `SEG_ELT` | — |
| 必填 | `scale_by` | `FLOAT` | 0.01 ～ 8.0 |
| 输出 1 | `SEG_ELT` | `SEG_ELT` | — |

<a name="node-168"></a>

### SEGS Assign (label)

工作流标识 `ImpactSEGSLabelAssign`　·　菜单 `ImpactPack/Util`

![SEGS Assign (label) · 接线图](art/node-168.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `segs` | `SEGS` | — |
| 必填 | `labels` | `STRING` | 文本 |
| 输出 1 | `SEGS` | `SEGS` | — |

<a name="node-169"></a>

### SEGS Concat

工作流标识 `ImpactSEGSConcat`　·　菜单 `ImpactPack/Util`

![SEGS Concat · 接线图](art/node-169.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `segs1` | `SEGS` | — |
| 输出 1 | `SEGS` | `SEGS` | — |

<a name="node-170"></a>

### SEGS Filter (intersection)

工作流标识 `ImpactSEGSIntersectionFilter`　·　菜单 `ImpactPack/Util`

![SEGS Filter (intersection) · 接线图](art/node-170.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `segs1` | `SEGS` | — |
| 必填 | `segs2` | `SEGS` | — |
| 必填 | `ioa_threshold` | `FLOAT` | 0.0 ～ 1.0 |
| 输出 1 | `filtered_SEGS` | `SEGS` | — |

[返回节点索引](../README.md#catalog)　·　[上一页](ports-16.md)　·　[下一页](ports-18.md)
