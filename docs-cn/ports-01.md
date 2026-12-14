# Impact Pack · 接线图册

[返回节点索引](../README.md#catalog)　·　[下一页](ports-02.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [ONNXDetectorProvider](#node-1) | `ONNXDetectorProvider` | 1 / 0 | `BBOX_DETECTOR` |
| [SAMLoader (Impact)](#node-2) | `SAMLoader` | 2 / 0 | `SAM_MODEL` |
| [ImpactDummyInput](#node-3) | `ImpactDummyInput` | 0 / 0 | `*` |
| [ImpactLogger](#node-4) | `ImpactLogger` | 2 / 0 | 执行终点 |
| [CoreMLDetailerHookProvider](#node-5) | `CoreMLDetailerHookProvider` | 1 / 0 | `DETAILER_HOOK` |
| [CustomSamplerDetailerHookProvider](#node-6) | `CustomSamplerDetailerHookProvider` | 1 / 0 | `DETAILER_HOOK` |
| [DenoiseSchedulerDetailerHookProvider](#node-7) | `DenoiseSchedulerDetailerHookProvider` | 2 / 0 | `DETAILER_HOOK` |
| [Detailer (SEGS)](#node-8) | `DetailerForEach` | 21 / 6 | `IMAGE` |
| [Detailer (SEGS) with auto retry](#node-9) | `DetailerForEachAutoRetry` | 22 / 6 | `IMAGE` |
| [Detailer (SEGS/pipe)](#node-10) | `DetailerForEachPipe` | 18 / 7 | `IMAGE` · `SEGS` · `BASIC_PIPE` |

<a name="node-1"></a>

### ONNXDetectorProvider

工作流标识 `ONNXDetectorProvider`　·　菜单 `ImpactPack`

![ONNXDetectorProvider · 接线图](art/node-001.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `model_name` | `COMBO` | 下拉选项 |
| 输出 1 | `BBOX_DETECTOR` | `BBOX_DETECTOR` | — |

<a name="node-2"></a>

### SAMLoader (Impact)

工作流标识 `SAMLoader`　·　菜单 `ImpactPack`

![SAMLoader (Impact) · 接线图](art/node-002.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `model_name` | `COMBO` | 下拉选项 |
| 必填 | `device_mode` | `COMBO` | 下拉选项 |
| 输出 1 | `SAM_MODEL` | `SAM_MODEL` | — |

<a name="node-3"></a>

### ImpactDummyInput

工作流标识 `ImpactDummyInput`　·　菜单 `ImpactPack/Debug`

![ImpactDummyInput · 接线图](art/node-003.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 输出 1 | `*` | `*` | 通配类型 |

<a name="node-4"></a>

### ImpactLogger

工作流标识 `ImpactLogger`　·　菜单 `ImpactPack/Debug`

![ImpactLogger · 接线图](art/node-004.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `data` | `*` | 通配类型 |
| 必填 | `text` | `STRING` | 文本 |

可作为工作流执行终点。

<a name="node-5"></a>

### CoreMLDetailerHookProvider

工作流标识 `CoreMLDetailerHookProvider`　·　菜单 `ImpactPack/Detailer`

![CoreMLDetailerHookProvider · 接线图](art/node-005.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `mode` | `COMBO` | `512x512` / `768x768` / `512x768` / `768x512` |
| 输出 1 | `DETAILER_HOOK` | `DETAILER_HOOK` | — |

<a name="node-6"></a>

### CustomSamplerDetailerHookProvider

工作流标识 `CustomSamplerDetailerHookProvider`　·　菜单 `ImpactPack/Detailer`

![CustomSamplerDetailerHookProvider · 接线图](art/node-006.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `sampler` | `SAMPLER` | 采样器 |
| 输出 1 | `DETAILER_HOOK` | `DETAILER_HOOK` | — |

<a name="node-7"></a>

### DenoiseSchedulerDetailerHookProvider

工作流标识 `DenoiseSchedulerDetailerHookProvider`　·　菜单 `ImpactPack/Detailer`

![DenoiseSchedulerDetailerHookProvider · 接线图](art/node-007.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `schedule_for_cycle` | `COMBO` | 下拉选项 |
| 必填 | `target_denoise` | `FLOAT` | 0.0 ～ 1.0 |
| 输出 1 | `DETAILER_HOOK` | `DETAILER_HOOK` | — |

<a name="node-8"></a>

### Detailer (SEGS)

工作流标识 `DetailerForEach`　·　菜单 `ImpactPack/Detailer`

![Detailer (SEGS) · 接线图](art/node-008.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `segs` | `SEGS` | — |
| 必填 | `model` | `MODEL` | 扩散模型 |
| 必填 | `clip` | `CLIP` | 文本编码器 |
| 必填 | `vae` | `VAE` | 图像编解码器 |
| 必填 | `guide_size` | `FLOAT` | 64 ～ 16384 |
| 必填 | `guide_size_for` | `BOOLEAN` | 布尔值 |
| 必填 | `max_size` | `FLOAT` | 64 ～ 16384 |
| 必填 | `seed` | `INT` | 整数 |
| 必填 | `steps` | `INT` | 1 ～ 10000 |
| 必填 | `cfg` | `FLOAT` | 0.0 ～ 100.0 |
| 必填 | `sampler_name` | `COMBO` | 下拉选项 |
| 必填 | `scheduler` | `COMBO` | 下拉选项 |
| 必填 | `positive` | `CONDITIONING` | 条件数据 |
| 必填 | `negative` | `CONDITIONING` | 条件数据 |
| 必填 | `denoise` | `FLOAT` | 0.0001 ～ 1.0 |
| 必填 | `feather` | `INT` | 0 ～ 100 |
| 必填 | `noise_mask` | `BOOLEAN` | 布尔值 |
| 必填 | `force_inpaint` | `BOOLEAN` | 布尔值 |
| 必填 | `wildcard` | `STRING` | 文本 |
| 必填 | `cycle` | `INT` | 1 ～ 10 |
| 可选 | `detailer_hook` | `DETAILER_HOOK` | — |
| 可选 | `inpaint_model` | `BOOLEAN` | 布尔值 |
| 可选 | `noise_mask_feather` | `INT` | 0 ～ 100 |
| 可选 | `scheduler_func_opt` | `SCHEDULER_FUNC` | — |
| 可选 | `tiled_encode` | `BOOLEAN` | 布尔值 |
| 可选 | `tiled_decode` | `BOOLEAN` | 布尔值 |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |

<a name="node-9"></a>

### Detailer (SEGS) with auto retry

工作流标识 `DetailerForEachAutoRetry`　·　菜单 `ImpactPack/Detailer`

![Detailer (SEGS) with auto retry · 接线图](art/node-009.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `segs` | `SEGS` | — |
| 必填 | `model` | `MODEL` | 扩散模型 |
| 必填 | `clip` | `CLIP` | 文本编码器 |
| 必填 | `vae` | `VAE` | 图像编解码器 |
| 必填 | `guide_size` | `FLOAT` | 64 ～ 16384 |
| 必填 | `guide_size_for` | `BOOLEAN` | 布尔值 |
| 必填 | `max_size` | `FLOAT` | 64 ～ 16384 |
| 必填 | `seed` | `INT` | 整数 |
| 必填 | `steps` | `INT` | 1 ～ 10000 |
| 必填 | `cfg` | `FLOAT` | 0.0 ～ 100.0 |
| 必填 | `sampler_name` | `COMBO` | 下拉选项 |
| 必填 | `scheduler` | `COMBO` | 下拉选项 |
| 必填 | `positive` | `CONDITIONING` | 条件数据 |
| 必填 | `negative` | `CONDITIONING` | 条件数据 |
| 必填 | `denoise` | `FLOAT` | 0.0001 ～ 1.0 |
| 必填 | `feather` | `INT` | 0 ～ 100 |
| 必填 | `noise_mask` | `BOOLEAN` | 布尔值 |
| 必填 | `force_inpaint` | `BOOLEAN` | 布尔值 |
| 必填 | `wildcard` | `STRING` | 文本 |
| 必填 | `cycle` | `INT` | 1 ～ 10 |
| 必填 | `max_retries` | `INT` | 1 ～ 10 |
| 可选 | `detailer_hook` | `DETAILER_HOOK` | — |
| 可选 | `inpaint_model` | `BOOLEAN` | 布尔值 |
| 可选 | `noise_mask_feather` | `INT` | 0 ～ 100 |
| 可选 | `scheduler_func_opt` | `SCHEDULER_FUNC` | — |
| 可选 | `tiled_encode` | `BOOLEAN` | 布尔值 |
| 可选 | `tiled_decode` | `BOOLEAN` | 布尔值 |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |

<a name="node-10"></a>

### Detailer (SEGS/pipe)

工作流标识 `DetailerForEachPipe`　·　菜单 `ImpactPack/Detailer`

![Detailer (SEGS/pipe) · 接线图](art/node-010.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `segs` | `SEGS` | — |
| 必填 | `guide_size` | `FLOAT` | 64 ～ 16384 |
| 必填 | `guide_size_for` | `BOOLEAN` | 布尔值 |
| 必填 | `max_size` | `FLOAT` | 64 ～ 16384 |
| 必填 | `seed` | `INT` | 整数 |
| 必填 | `steps` | `INT` | 1 ～ 10000 |
| 必填 | `cfg` | `FLOAT` | 0.0 ～ 100.0 |
| 必填 | `sampler_name` | `COMBO` | 下拉选项 |
| 必填 | `scheduler` | `COMBO` | 下拉选项 |
| 必填 | `denoise` | `FLOAT` | 0.0001 ～ 1.0 |
| 必填 | `feather` | `INT` | 0 ～ 100 |
| 必填 | `noise_mask` | `BOOLEAN` | 布尔值 |
| 必填 | `force_inpaint` | `BOOLEAN` | 布尔值 |
| 必填 | `basic_pipe` | `BASIC_PIPE` | — |
| 必填 | `wildcard` | `STRING` | 文本 |
| 必填 | `refiner_ratio` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `cycle` | `INT` | 1 ～ 10 |
| 可选 | `detailer_hook` | `DETAILER_HOOK` | — |
| 可选 | `refiner_basic_pipe_opt` | `BASIC_PIPE` | — |
| 可选 | `inpaint_model` | `BOOLEAN` | 布尔值 |
| 可选 | `noise_mask_feather` | `INT` | 0 ～ 100 |
| 可选 | `scheduler_func_opt` | `SCHEDULER_FUNC` | — |
| 可选 | `tiled_encode` | `BOOLEAN` | 布尔值 |
| 可选 | `tiled_decode` | `BOOLEAN` | 布尔值 |
| 输出 1 | `image` | `IMAGE` | 图像批次 |
| 输出 2 | `segs` | `SEGS` | — |
| 输出 3 | `basic_pipe` | `BASIC_PIPE` | — |
| 输出 4 | `cnet_images` | `IMAGE` | 列表 |

[返回节点索引](../README.md#catalog)　·　[下一页](ports-02.md)
