# Impact Pack · Node reference

[Node index](nodes.md) · [Next](ports-02.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [ONNXDetectorProvider](#node-1) | `ONNXDetectorProvider` | 1 / 0 | `BBOX_DETECTOR` |
| [SAMLoader (Impact)](#node-2) | `SAMLoader` | 2 / 0 | `SAM_MODEL` |
| [ImpactDummyInput](#node-3) | `ImpactDummyInput` | 0 / 0 | `*` |
| [ImpactLogger](#node-4) | `ImpactLogger` | 2 / 0 | Output node |
| [CoreMLDetailerHookProvider](#node-5) | `CoreMLDetailerHookProvider` | 1 / 0 | `DETAILER_HOOK` |
| [CustomSamplerDetailerHookProvider](#node-6) | `CustomSamplerDetailerHookProvider` | 1 / 0 | `DETAILER_HOOK` |
| [DenoiseSchedulerDetailerHookProvider](#node-7) | `DenoiseSchedulerDetailerHookProvider` | 2 / 0 | `DETAILER_HOOK` |
| [Detailer (SEGS)](#node-8) | `DetailerForEach` | 21 / 6 | `IMAGE` |
| [Detailer (SEGS) with auto retry](#node-9) | `DetailerForEachAutoRetry` | 22 / 6 | `IMAGE` |
| [Detailer (SEGS/pipe)](#node-10) | `DetailerForEachPipe` | 18 / 7 | `IMAGE` · `SEGS` · `BASIC_PIPE` |

<a name="node-1"></a>

### ONNXDetectorProvider

Workflow ID `ONNXDetectorProvider` · Menu `ImpactPack`

![ONNXDetectorProvider · wiring diagram](../docs-cn/art/node-001.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `model_name` | `COMBO` | Dropdown |
| Output 1 | `BBOX_DETECTOR` | `BBOX_DETECTOR` | — |

<a name="node-2"></a>

### SAMLoader (Impact)

Workflow ID `SAMLoader` · Menu `ImpactPack`

![SAMLoader (Impact) · wiring diagram](../docs-cn/art/node-002.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `model_name` | `COMBO` | Dropdown |
| Required | `device_mode` | `COMBO` | Dropdown |
| Output 1 | `SAM_MODEL` | `SAM_MODEL` | — |

<a name="node-3"></a>

### ImpactDummyInput

Workflow ID `ImpactDummyInput` · Menu `ImpactPack/Debug`

![ImpactDummyInput · wiring diagram](../docs-cn/art/node-003.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Output 1 | `*` | `*` | Wildcard |

<a name="node-4"></a>

### ImpactLogger

Workflow ID `ImpactLogger` · Menu `ImpactPack/Debug`

![ImpactLogger · wiring diagram](../docs-cn/art/node-004.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `data` | `*` | Wildcard |
| Required | `text` | `STRING` | Text |

This node can serve as a workflow output.

<a name="node-5"></a>

### CoreMLDetailerHookProvider

Workflow ID `CoreMLDetailerHookProvider` · Menu `ImpactPack/Detailer`

![CoreMLDetailerHookProvider · wiring diagram](../docs-cn/art/node-005.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `mode` | `COMBO` | `512x512` / `768x768` / `512x768` / `768x512` |
| Output 1 | `DETAILER_HOOK` | `DETAILER_HOOK` | — |

<a name="node-6"></a>

### CustomSamplerDetailerHookProvider

Workflow ID `CustomSamplerDetailerHookProvider` · Menu `ImpactPack/Detailer`

![CustomSamplerDetailerHookProvider · wiring diagram](../docs-cn/art/node-006.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `sampler` | `SAMPLER` | Sampler |
| Output 1 | `DETAILER_HOOK` | `DETAILER_HOOK` | — |

<a name="node-7"></a>

### DenoiseSchedulerDetailerHookProvider

Workflow ID `DenoiseSchedulerDetailerHookProvider` · Menu `ImpactPack/Detailer`

![DenoiseSchedulerDetailerHookProvider · wiring diagram](../docs-cn/art/node-007.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `schedule_for_cycle` | `COMBO` | Dropdown |
| Required | `target_denoise` | `FLOAT` | 0.0 to 1.0 |
| Output 1 | `DETAILER_HOOK` | `DETAILER_HOOK` | — |

<a name="node-8"></a>

### Detailer (SEGS)

Workflow ID `DetailerForEach` · Menu `ImpactPack/Detailer`

![Detailer (SEGS) · wiring diagram](../docs-cn/art/node-008.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Required | `segs` | `SEGS` | — |
| Required | `model` | `MODEL` | Diffusion model |
| Required | `clip` | `CLIP` | Text encoder |
| Required | `vae` | `VAE` | VAE |
| Required | `guide_size` | `FLOAT` | 64 to 16384 |
| Required | `guide_size_for` | `BOOLEAN` | Boolean |
| Required | `max_size` | `FLOAT` | 64 to 16384 |
| Required | `seed` | `INT` | Integer |
| Required | `steps` | `INT` | 1 to 10000 |
| Required | `cfg` | `FLOAT` | 0.0 to 100.0 |
| Required | `sampler_name` | `COMBO` | Dropdown |
| Required | `scheduler` | `COMBO` | Dropdown |
| Required | `positive` | `CONDITIONING` | Conditioning |
| Required | `negative` | `CONDITIONING` | Conditioning |
| Required | `denoise` | `FLOAT` | 0.0001 to 1.0 |
| Required | `feather` | `INT` | 0 to 100 |
| Required | `noise_mask` | `BOOLEAN` | Boolean |
| Required | `force_inpaint` | `BOOLEAN` | Boolean |
| Required | `wildcard` | `STRING` | Text |
| Required | `cycle` | `INT` | 1 to 10 |
| Optional | `detailer_hook` | `DETAILER_HOOK` | — |
| Optional | `inpaint_model` | `BOOLEAN` | Boolean |
| Optional | `noise_mask_feather` | `INT` | 0 to 100 |
| Optional | `scheduler_func_opt` | `SCHEDULER_FUNC` | — |
| Optional | `tiled_encode` | `BOOLEAN` | Boolean |
| Optional | `tiled_decode` | `BOOLEAN` | Boolean |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |

<a name="node-9"></a>

### Detailer (SEGS) with auto retry

Workflow ID `DetailerForEachAutoRetry` · Menu `ImpactPack/Detailer`

![Detailer (SEGS) with auto retry · wiring diagram](../docs-cn/art/node-009.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Required | `segs` | `SEGS` | — |
| Required | `model` | `MODEL` | Diffusion model |
| Required | `clip` | `CLIP` | Text encoder |
| Required | `vae` | `VAE` | VAE |
| Required | `guide_size` | `FLOAT` | 64 to 16384 |
| Required | `guide_size_for` | `BOOLEAN` | Boolean |
| Required | `max_size` | `FLOAT` | 64 to 16384 |
| Required | `seed` | `INT` | Integer |
| Required | `steps` | `INT` | 1 to 10000 |
| Required | `cfg` | `FLOAT` | 0.0 to 100.0 |
| Required | `sampler_name` | `COMBO` | Dropdown |
| Required | `scheduler` | `COMBO` | Dropdown |
| Required | `positive` | `CONDITIONING` | Conditioning |
| Required | `negative` | `CONDITIONING` | Conditioning |
| Required | `denoise` | `FLOAT` | 0.0001 to 1.0 |
| Required | `feather` | `INT` | 0 to 100 |
| Required | `noise_mask` | `BOOLEAN` | Boolean |
| Required | `force_inpaint` | `BOOLEAN` | Boolean |
| Required | `wildcard` | `STRING` | Text |
| Required | `cycle` | `INT` | 1 to 10 |
| Required | `max_retries` | `INT` | 1 to 10 |
| Optional | `detailer_hook` | `DETAILER_HOOK` | — |
| Optional | `inpaint_model` | `BOOLEAN` | Boolean |
| Optional | `noise_mask_feather` | `INT` | 0 to 100 |
| Optional | `scheduler_func_opt` | `SCHEDULER_FUNC` | — |
| Optional | `tiled_encode` | `BOOLEAN` | Boolean |
| Optional | `tiled_decode` | `BOOLEAN` | Boolean |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |

<a name="node-10"></a>

### Detailer (SEGS/pipe)

Workflow ID `DetailerForEachPipe` · Menu `ImpactPack/Detailer`

![Detailer (SEGS/pipe) · wiring diagram](../docs-cn/art/node-010.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Required | `segs` | `SEGS` | — |
| Required | `guide_size` | `FLOAT` | 64 to 16384 |
| Required | `guide_size_for` | `BOOLEAN` | Boolean |
| Required | `max_size` | `FLOAT` | 64 to 16384 |
| Required | `seed` | `INT` | Integer |
| Required | `steps` | `INT` | 1 to 10000 |
| Required | `cfg` | `FLOAT` | 0.0 to 100.0 |
| Required | `sampler_name` | `COMBO` | Dropdown |
| Required | `scheduler` | `COMBO` | Dropdown |
| Required | `denoise` | `FLOAT` | 0.0001 to 1.0 |
| Required | `feather` | `INT` | 0 to 100 |
| Required | `noise_mask` | `BOOLEAN` | Boolean |
| Required | `force_inpaint` | `BOOLEAN` | Boolean |
| Required | `basic_pipe` | `BASIC_PIPE` | — |
| Required | `wildcard` | `STRING` | Text |
| Required | `refiner_ratio` | `FLOAT` | 0.0 to 1.0 |
| Required | `cycle` | `INT` | 1 to 10 |
| Optional | `detailer_hook` | `DETAILER_HOOK` | — |
| Optional | `refiner_basic_pipe_opt` | `BASIC_PIPE` | — |
| Optional | `inpaint_model` | `BOOLEAN` | Boolean |
| Optional | `noise_mask_feather` | `INT` | 0 to 100 |
| Optional | `scheduler_func_opt` | `SCHEDULER_FUNC` | — |
| Optional | `tiled_encode` | `BOOLEAN` | Boolean |
| Optional | `tiled_decode` | `BOOLEAN` | Boolean |
| Output 1 | `image` | `IMAGE` | Image batch |
| Output 2 | `segs` | `SEGS` | — |
| Output 3 | `basic_pipe` | `BASIC_PIPE` | — |
| Output 4 | `cnet_images` | `IMAGE` | List |

[Node index](nodes.md) · [Next](ports-02.md)
