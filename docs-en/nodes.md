# Impact Pack · Node index

[Back to README](../README.en.md) · [简体中文](../docs-cn/nodes.md)

Nodes are grouped by ComfyUI menu. Select a node for its wiring diagram, parameters and outputs. Use the exact `class_type` in API workflows.

Solid lines indicate required inputs and outputs. Dashed lines indicate optional inputs. Diagrams show up to four ports per group. The tables list every port in order.

<details>
<summary>Jump to a menu</summary>

- [ImpactPack](#group-1) (2)
- [ImpactPack/Debug](#group-2) (2)
- [ImpactPack/Detailer](#group-3) (16)
- [ImpactPack/Detector](#group-4) (11)
- [ImpactPack/HuggingFace](#group-5) (2)
- [ImpactPack/Logic](#group-6) (15)
- [ImpactPack/Logic/_for_test](#group-7) (10)
- [ImpactPack/Operation](#group-8) (18)
- [ImpactPack/Pipe](#group-9) (15)
- [ImpactPack/Prompt](#group-10) (2)
- [ImpactPack/Regional](#group-11) (4)
- [ImpactPack/Sampler](#group-12) (5)
- [ImpactPack/Simple](#group-13) (2)
- [ImpactPack/Upscale](#group-14) (18)
- [ImpactPack/Util](#group-15) (70)
- [ImpactPack/__for_testing](#group-16) (1)
- [ImpactPack/sampling](#group-17) (4)

</details>

<a name="group-1"></a>

### ImpactPack

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [ONNXDetectorProvider](ports-01.md#node-1) | `ONNXDetectorProvider` | 1 / 0 | `BBOX_DETECTOR` |
| [SAMLoader (Impact)](ports-01.md#node-2) | `SAMLoader` | 2 / 0 | `SAM_MODEL` |

<a name="group-2"></a>

### ImpactPack/Debug

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [ImpactDummyInput](ports-01.md#node-3) | `ImpactDummyInput` | 0 / 0 | `*` |
| [ImpactLogger](ports-01.md#node-4) | `ImpactLogger` | 2 / 0 | Output node |

<a name="group-3"></a>

### ImpactPack/Detailer

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [CoreMLDetailerHookProvider](ports-01.md#node-5) | `CoreMLDetailerHookProvider` | 1 / 0 | `DETAILER_HOOK` |
| [CustomSamplerDetailerHookProvider](ports-01.md#node-6) | `CustomSamplerDetailerHookProvider` | 1 / 0 | `DETAILER_HOOK` |
| [DenoiseSchedulerDetailerHookProvider](ports-01.md#node-7) | `DenoiseSchedulerDetailerHookProvider` | 2 / 0 | `DETAILER_HOOK` |
| [Detailer (SEGS)](ports-01.md#node-8) | `DetailerForEach` | 21 / 6 | `IMAGE` |
| [Detailer (SEGS) with auto retry](ports-01.md#node-9) | `DetailerForEachAutoRetry` | 22 / 6 | `IMAGE` |
| [Detailer (SEGS/pipe)](ports-01.md#node-10) | `DetailerForEachPipe` | 18 / 7 | `IMAGE` · `SEGS` · `BASIC_PIPE` |
| [Detailer For Video (SEGS/pipe)](ports-02.md#node-11) | `DetailerForEachPipeForAnimateDiff` | 14 / 4 | `IMAGE` · `SEGS` · `BASIC_PIPE` |
| [DetailerDebug (SEGS)](ports-02.md#node-12) | `DetailerForEachDebug` | 21 / 6 | `IMAGE` |
| [DetailerDebug (SEGS/pipe)](ports-02.md#node-13) | `DetailerForEachDebugPipe` | 18 / 7 | `IMAGE` · `SEGS` · `BASIC_PIPE` |
| [MaskDetailer (pipe)](ports-02.md#node-14) | `MaskDetailerPipe` | 19 / 7 | `IMAGE` · `BASIC_PIPE` |
| [NoiseInjectionDetailerHookProvider](ports-02.md#node-15) | `NoiseInjectionDetailerHookProvider` | 5 / 0 | `DETAILER_HOOK` |
| [SEGSDetailer](ports-02.md#node-16) | `SEGSDetailer` | 17 / 4 | `SEGS` · `IMAGE` |
| [SEGSDetailer For Video (SEGS/pipe)](ports-02.md#node-17) | `SEGSDetailerForAnimateDiff` | 13 / 3 | `SEGS` · `IMAGE` |
| [SEGSPaste](ports-02.md#node-18) | `SEGSPaste` | 4 / 1 | `IMAGE` |
| [UnsamplerDetailerHookProvider](ports-02.md#node-19) | `UnsamplerDetailerHookProvider` | 11 / 0 | `DETAILER_HOOK` |
| [VariationNoiseDetailerHookProvider](ports-02.md#node-20) | `VariationNoiseDetailerHookProvider` | 2 / 0 | `DETAILER_HOOK` |

<a name="group-4"></a>

### ImpactPack/Detector

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [BBOX Detector (combined)](ports-03.md#node-21) | `BboxDetectorCombined_v2` | 4 / 0 | `MASK` |
| [BBOX Detector (SEGS)](ports-03.md#node-22) | `BboxDetectorSEGS` | 7 / 1 | `SEGS` |
| [ONNX Detector (SEGS/legacy) - use BBOXDetector](ports-03.md#node-23) | `ONNXDetectorSEGS` | 7 / 1 | `SEGS` |
| [SAM2 Video Detector (SEGS)](ports-03.md#node-24) | `ImpactSAM2VideoDetectorSEGS` | 7 / 0 | `SEGS` |
| [SAMDetector (combined)](ports-03.md#node-25) | `SAMDetectorCombined` | 9 / 0 | `MASK` |
| [SAMDetector (segmented)](ports-03.md#node-26) | `SAMDetectorSegmented` | 9 / 0 | `MASK` |
| [SEGM Detector (combined)](ports-03.md#node-27) | `SegmDetectorCombined_v2` | 4 / 0 | `MASK` |
| [SEGM Detector (SEGS)](ports-03.md#node-28) | `SegmDetectorSEGS` | 7 / 1 | `SEGS` |
| [Simple Detector (SEGS)](ports-03.md#node-29) | `ImpactSimpleDetectorSEGS` | 10 / 3 | `SEGS` |
| [Simple Detector (SEGS/pipe)](ports-03.md#node-30) | `ImpactSimpleDetectorSEGSPipe` | 10 / 1 | `SEGS` |
| [Simple Detector for Video (SEGS)](ports-04.md#node-31) | `ImpactSimpleDetectorSEGS_for_AD` | 10 / 4 | `SEGS` |

<a name="group-5"></a>

### ImpactPack/HuggingFace

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [HF Transformers Classifier Provider](ports-04.md#node-32) | `ImpactHFTransformersClassifierProvider` | 3 / 0 | `TRANSFORMERS_CLASSIFIER` |
| [SEGS Classify](ports-04.md#node-33) | `ImpactSEGSClassify` | 4 / 1 | `SEGS` · `STRING` |

<a name="group-6"></a>

### ImpactPack/Logic

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [Control Bridge](ports-04.md#node-34) | `ImpactControlBridge` | 3 / 0 | `*` |
| [ImpactBoolean](ports-04.md#node-35) | `ImpactBoolean` | 1 / 0 | `BOOLEAN` |
| [ImpactCompare](ports-04.md#node-36) | `ImpactCompare` | 3 / 0 | `BOOLEAN` |
| [ImpactConditionalBranch](ports-04.md#node-37) | `ImpactConditionalBranch` | 3 / 0 | `*` |
| [ImpactConditionalBranchSelMode](ports-04.md#node-38) | `ImpactConditionalBranchSelMode` | 1 / 2 | `*` |
| [ImpactConditionalStopIteration](ports-04.md#node-39) | `ImpactConditionalStopIteration` | 1 / 0 | Output node |
| [ImpactConvertDataType](ports-04.md#node-40) | `ImpactConvertDataType` | 1 / 0 | `STRING` · `FLOAT` · `INT` … |
| [ImpactFloat](ports-05.md#node-41) | `ImpactFloat` | 1 / 0 | `FLOAT` |
| [ImpactIfNone](ports-05.md#node-42) | `ImpactIfNone` | 0 / 2 | `*` · `BOOLEAN` |
| [ImpactInt](ports-05.md#node-43) | `ImpactInt` | 1 / 0 | `INT` |
| [ImpactLogicalOperators](ports-05.md#node-44) | `ImpactLogicalOperators` | 3 / 0 | `BOOLEAN` |
| [ImpactNeg](ports-05.md#node-45) | `ImpactNeg` | 1 / 0 | `BOOLEAN` |
| [ImpactValueReceiver](ports-05.md#node-46) | `ImpactValueReceiver` | 3 / 0 | `*` |
| [ImpactValueSender](ports-05.md#node-47) | `ImpactValueSender` | 2 / 1 | `*` |
| [SEGS isn&#x27;t Empty](ports-05.md#node-48) | `ImpactIsNotEmptySEGS` | 1 / 0 | `BOOLEAN` |

<a name="group-7"></a>

### ImpactPack/Logic/_for_test

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [ImpactImageInfo](ports-05.md#node-49) | `ImpactImageInfo` | 1 / 0 | `INT` |
| [ImpactLatentInfo](ports-05.md#node-50) | `ImpactLatentInfo` | 1 / 0 | `INT` |
| [ImpactMinMax](ports-06.md#node-51) | `ImpactMinMax` | 3 / 0 | `INT` |
| [Queue Trigger](ports-06.md#node-52) | `ImpactQueueTrigger` | 2 / 0 | `*` |
| [Queue Trigger (Countdown)](ports-06.md#node-53) | `ImpactQueueTriggerCountdown` | 3 / 1 | `*` · `INT` |
| [Remote Boolean (on prompt)](ports-06.md#node-54) | `ImpactRemoteBoolean` | 3 / 0 | Output node |
| [Remote Int (on prompt)](ports-06.md#node-55) | `ImpactRemoteInt` | 3 / 0 | Output node |
| [Set Mute State](ports-06.md#node-56) | `ImpactNodeSetMuteState` | 3 / 0 | `*` |
| [Set Widget Value](ports-06.md#node-57) | `ImpactSetWidgetValue` | 3 / 4 | `*` |
| [Sleep](ports-06.md#node-58) | `ImpactSleep` | 2 / 0 | `*` |

<a name="group-8"></a>

### ImpactPack/Operation

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [Flatten Mask Batch](ports-06.md#node-59) | `ImpactFlattenMask` | 1 / 0 | `MASK` |
| [Image List to Image Batch](ports-06.md#node-60) | `ImageListToImageBatch` | 1 / 0 | `IMAGE` |
| [Mask Batch to Mask List](ports-07.md#node-61) | `MasksToMaskList` | 0 / 1 | `MASK` |
| [Mask List to Mask Batch](ports-07.md#node-62) | `MaskListToMaskBatch` | 1 / 0 | `MASK` |
| [Mask Rect Area](ports-07.md#node-63) | `MaskRectArea` | 5 / 0 | `MASK` |
| [Mask Rect Area (Advanced)](ports-07.md#node-64) | `MaskRectAreaAdvanced` | 7 / 0 | `MASK` |
| [MASK to SEGS](ports-07.md#node-65) | `MaskToSEGS` | 6 / 0 | `SEGS` |
| [MASK to SEGS for Video](ports-07.md#node-66) | `MaskToSEGS_for_AnimateDiff` | 6 / 0 | `SEGS` |
| [MediaPipe FaceMesh to SEGS](ports-07.md#node-67) | `MediaPipeFaceMeshToSEGS` | 14 / 0 | `SEGS` |
| [Pixelwise(MASK &amp; MASK)](ports-07.md#node-68) | `BitwiseAndMask` | 2 / 0 | `MASK` |
| [Pixelwise(MASK + MASK)](ports-07.md#node-69) | `AddMask` | 2 / 0 | `MASK` |
| [Pixelwise(MASK - MASK)](ports-07.md#node-70) | `SubtractMask` | 2 / 0 | `MASK` |
| [Pixelwise(SEGS &amp; MASK)](ports-08.md#node-71) | `ImpactSegsAndMask` | 2 / 0 | `SEGS` |
| [Pixelwise(SEGS &amp; MASKS ForEach)](ports-08.md#node-72) | `ImpactSegsAndMaskForEach` | 2 / 0 | `SEGS` |
| [Pixelwise(SEGS &amp; SEGS)](ports-08.md#node-73) | `BitwiseAndMaskForEach` | 2 / 0 | `SEGS` |
| [Pixelwise(SEGS - SEGS)](ports-08.md#node-74) | `SubtractMaskForEach` | 2 / 0 | `SEGS` |
| [SEGS to MASK (combined)](ports-08.md#node-75) | `SegsToCombinedMask` | 1 / 0 | `MASK` |
| [ToBinaryMask](ports-08.md#node-76) | `ToBinaryMask` | 2 / 0 | `MASK` |

<a name="group-9"></a>

### ImpactPack/Pipe

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [Any PIPE -&gt; BasicPipe](ports-08.md#node-77) | `AnyPipeToBasic` | 1 / 0 | `BASIC_PIPE` |
| [BasicPipe -&gt; DetailerPipe](ports-08.md#node-78) | `BasicPipeToDetailerPipe` | 5 / 3 | `DETAILER_PIPE` |
| [BasicPipe -&gt; DetailerPipe (SDXL)](ports-08.md#node-79) | `BasicPipeToDetailerPipeSDXL` | 6 / 3 | `DETAILER_PIPE` |
| [DetailerPipe -&gt; BasicPipe](ports-08.md#node-80) | `DetailerPipeToBasicPipe` | 1 / 0 | `BASIC_PIPE` |
| [Edit BasicPipe](ports-09.md#node-81) | `EditBasicPipe` | 1 / 5 | `BASIC_PIPE` |
| [Edit DetailerPipe](ports-09.md#node-82) | `EditDetailerPipe` | 4 / 9 | `DETAILER_PIPE` |
| [Edit DetailerPipe (SDXL)](ports-09.md#node-83) | `EditDetailerPipeSDXL` | 4 / 13 | `DETAILER_PIPE` |
| [FromBasicPipe](ports-09.md#node-84) | `FromBasicPipe` | 1 / 0 | `MODEL` · `CLIP` · `VAE` … |
| [FromBasicPipe\_v2](ports-09.md#node-85) | `FromBasicPipe_v2` | 1 / 0 | `BASIC_PIPE` · `MODEL` · `CLIP` … |
| [FromDetailer (SDXL/pipe)](ports-09.md#node-86) | `FromDetailerPipeSDXL` | 1 / 0 | `DETAILER_PIPE` · `MODEL` · `CLIP` … |
| [FromDetailerPipe](ports-09.md#node-87) | `FromDetailerPipe` | 1 / 0 | `MODEL` · `CLIP` · `VAE` … |
| [FromDetailerPipe\_v2](ports-09.md#node-88) | `FromDetailerPipe_v2` | 1 / 0 | `DETAILER_PIPE` · `MODEL` · `CLIP` … |
| [ToBasicPipe](ports-09.md#node-89) | `ToBasicPipe` | 5 / 0 | `BASIC_PIPE` |
| [ToDetailerPipe](ports-09.md#node-90) | `ToDetailerPipe` | 9 / 3 | `DETAILER_PIPE` |
| [ToDetailerPipeSDXL](ports-10.md#node-91) | `ToDetailerPipeSDXL` | 13 / 3 | `DETAILER_PIPE` |

<a name="group-10"></a>

### ImpactPack/Prompt

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [ImpactWildcardEncode](ports-10.md#node-92) | `ImpactWildcardEncode` | 8 / 0 | `MODEL` · `CLIP` · `CONDITIONING` … |
| [ImpactWildcardProcessor](ports-10.md#node-93) | `ImpactWildcardProcessor` | 5 / 0 | `STRING` |

<a name="group-11"></a>

### ImpactPack/Regional

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [CombineRegionalPrompts](ports-10.md#node-94) | `CombineRegionalPrompts` | 1 / 0 | `REGIONAL_PROMPTS` |
| [RegionalPrompt](ports-10.md#node-95) | `RegionalPrompt` | 2 / 3 | `REGIONAL_PROMPTS` |
| [RegionalSampler](ports-10.md#node-96) | `RegionalSampler` | 14 / 0 | `LATENT` |
| [RegionalSamplerAdvanced](ports-10.md#node-97) | `RegionalSamplerAdvanced` | 14 / 0 | `LATENT` |

<a name="group-12"></a>

### ImpactPack/Sampler

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [KSamplerAdvancedProvider](ports-10.md#node-98) | `KSamplerAdvancedProvider` | 5 / 2 | `KSAMPLER_ADVANCED` |
| [KSamplerProvider](ports-10.md#node-99) | `KSamplerProvider` | 7 / 1 | `KSAMPLER` |
| [TiledKSamplerProvider](ports-10.md#node-100) | `TiledKSamplerProvider` | 10 / 0 | `KSAMPLER` |
| [TwoAdvancedSamplersForMask](ports-11.md#node-101) | `TwoAdvancedSamplersForMask` | 8 / 0 | `LATENT` |
| [TwoSamplersForMask](ports-11.md#node-102) | `TwoSamplersForMask` | 4 / 0 | `LATENT` |

<a name="group-13"></a>

### ImpactPack/Simple

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [FaceDetailer](ports-11.md#node-103) | `FaceDetailer` | 31 / 8 | `IMAGE` · `MASK` · `DETAILER_PIPE` |
| [FaceDetailer (pipe)](ports-11.md#node-104) | `FaceDetailerPipe` | 26 / 5 | `IMAGE` · `MASK` · `DETAILER_PIPE` |

<a name="group-14"></a>

### ImpactPack/Upscale

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [CfgScheduleHookProvider](ports-11.md#node-105) | `CfgScheduleHookProvider` | 2 / 0 | `PK_HOOK` |
| [DenoiseScheduleHookProvider](ports-11.md#node-106) | `DenoiseScheduleHookProvider` | 2 / 0 | `PK_HOOK` |
| [DetailerHookCombine](ports-11.md#node-107) | `DetailerHookCombine` | 2 / 0 | `DETAILER_HOOK` |
| [Iterative Upscale (Image)](ports-11.md#node-108) | `IterativeImageUpscale` | 8 / 0 | `IMAGE` |
| [Iterative Upscale (Latent/on Pixel Space)](ports-11.md#node-109) | `IterativeLatentUpscale` | 7 / 0 | `LATENT` · `VAE` |
| [Latent Scale (on Pixel Space)](ports-11.md#node-110) | `LatentPixelScale` | 5 / 1 | `LATENT` · `IMAGE` |
| [NoiseInjectionHookProvider](ports-12.md#node-111) | `NoiseInjectionHookProvider` | 5 / 0 | `PK_HOOK` |
| [PixelKSampleHookCombine](ports-12.md#node-112) | `PixelKSampleHookCombine` | 2 / 0 | `PK_HOOK` |
| [PixelKSampleUpscalerProvider](ports-12.md#node-113) | `PixelKSampleUpscalerProvider` | 13 / 3 | `UPSCALER` |
| [PixelKSampleUpscalerProviderPipe](ports-12.md#node-114) | `PixelKSampleUpscalerProviderPipe` | 10 / 5 | `UPSCALER` |
| [PixelTiledKSampleUpscalerProvider](ports-12.md#node-115) | `PixelTiledKSampleUpscalerProvider` | 14 / 5 | `UPSCALER` |
| [PixelTiledKSampleUpscalerProviderPipe](ports-12.md#node-116) | `PixelTiledKSampleUpscalerProviderPipe` | 11 / 4 | `UPSCALER` |
| [StepsScheduleHookProvider](ports-12.md#node-117) | `StepsScheduleHookProvider` | 2 / 0 | `PK_HOOK` |
| [TwoSamplersForMask Upscaler Provider](ports-12.md#node-118) | `TwoSamplersForMaskUpscalerProvider` | 8 / 5 | `UPSCALER` |
| [TwoSamplersForMask Upscaler Provider (pipe)](ports-12.md#node-119) | `TwoSamplersForMaskUpscalerProviderPipe` | 8 / 5 | `UPSCALER` |
| [UnsamplerHookProvider](ports-12.md#node-120) | `UnsamplerHookProvider` | 11 / 0 | `PK_HOOK` |
| [Upscaler (SEGS)](ports-13.md#node-121) | `SEGSUpscaler` | 20 / 3 | `IMAGE` |
| [Upscaler (SEGS/pipe)](ports-13.md#node-122) | `SEGSUpscalerPipe` | 16 / 3 | `IMAGE` |

<a name="group-15"></a>

### ImpactPack/Util

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [Assemble (SEGS)](ports-13.md#node-123) | `ImpactAssembleSEGS` | 2 / 0 | `SEGS` |
| [BlackPatchRetryHookProvider](ports-13.md#node-124) | `BlackPatchRetryHookProvider` | 2 / 0 | `DETAILER_HOOK` |
| [CLIPSegDetectorProvider](ports-13.md#node-125) | `CLIPSegDetectorProvider` | 4 / 0 | `BBOX_DETECTOR` |
| [Combine Conditionings](ports-13.md#node-126) | `ImpactCombineConditionings` | 1 / 0 | `CONDITIONING` |
| [Concat Conditionings](ports-13.md#node-127) | `ImpactConcatConditionings` | 1 / 0 | `CONDITIONING` |
| [ControlNetApply (SEGS)](ports-13.md#node-128) | `ImpactControlNetApplyAdvancedSEGS` | 5 / 3 | `SEGS` |
| [ControlNetApply (SEGS) - DEPRECATED](ports-13.md#node-129) | `ImpactControlNetApplySEGS` | 3 / 2 | `SEGS` |
| [Count Elts in SEGS](ports-13.md#node-130) | `ImpactCount_Elts_in_SEGS` | 1 / 0 | `INT` |
| [Decompose (SEGS)](ports-14.md#node-131) | `ImpactDecomposeSEGS` | 1 / 0 | `SEGS_HEADER` · `SEG_ELT` |
| [Dilate Mask](ports-14.md#node-132) | `ImpactDilateMask` | 2 / 0 | `MASK` |
| [Dilate Mask (SEG\_ELT)](ports-14.md#node-133) | `ImpactDilate_Mask_SEG_ELT` | 2 / 0 | `SEG_ELT` |
| [Dilate Mask (SEGS)](ports-14.md#node-134) | `ImpactDilateMaskInSEGS` | 2 / 0 | `SEGS` |
| [Edit SEG\_ELT](ports-14.md#node-135) | `ImpactEdit_SEG_ELT` | 1 / 7 | `SEG_ELT` |
| [EmptySegs](ports-14.md#node-136) | `EmptySegs` | 0 / 0 | `SEGS` |
| [Execution Order Controller](ports-14.md#node-137) | `ImpactExecutionOrderController` | 2 / 0 | `*` |
| [From SEG\_ELT](ports-14.md#node-138) | `ImpactFrom_SEG_ELT` | 1 / 0 | `SEG_ELT` · `IMAGE` · `MASK` … |
| [From SEG\_ELT bbox](ports-14.md#node-139) | `ImpactFrom_SEG_ELT_bbox` | 1 / 0 | `INT` |
| [From SEG\_ELT crop\_region](ports-14.md#node-140) | `ImpactFrom_SEG_ELT_crop_region` | 1 / 0 | `INT` |
| [Gaussian Blur Mask](ports-15.md#node-141) | `ImpactGaussianBlurMask` | 3 / 0 | `MASK` |
| [Gaussian Blur Mask (SEGS)](ports-15.md#node-142) | `ImpactGaussianBlurMaskInSEGS` | 3 / 0 | `SEGS` |
| [Image Batch to Image List](ports-15.md#node-143) | `ImpactImageBatchToImageList` | 1 / 0 | `IMAGE` |
| [Image Receiver](ports-15.md#node-144) | `ImageReceiver` | 5 / 0 | `IMAGE` · `MASK` |
| [Image Sender](ports-15.md#node-145) | `ImageSender` | 3 / 0 | `IMAGE` |
| [Impact Scheduler Adapter](ports-15.md#node-146) | `ImpactSchedulerAdapter` | 2 / 0 | `COMBO` |
| [ImpactControlNetClearSEGS](ports-15.md#node-147) | `ImpactControlNetClearSEGS` | 1 / 0 | `SEGS` |
| [Inversed Switch (Any)](ports-15.md#node-148) | `ImpactInversedSwitch` | 2 / 1 | `*` |
| [IPAdapterApply (SEGS)](ports-15.md#node-149) | `ImpactIPAdapterApplySEGS` | 12 / 2 | `SEGS` |
| [LamaRemoverDetailerHookProvider](ports-15.md#node-150) | `LamaRemoverDetailerHookProvider` | 3 / 0 | `DETAILER_HOOK` |
| [LatentReceiver](ports-16.md#node-151) | `LatentReceiver` | 3 / 0 | `LATENT` |
| [LatentSender](ports-16.md#node-152) | `LatentSender` | 4 / 0 | Output node |
| [List Bridge](ports-16.md#node-153) | `ImpactListBridge` | 1 / 0 | `*` |
| [Make Image Batch](ports-16.md#node-154) | `ImpactMakeImageBatch` | 0 / 1 | `IMAGE` |
| [Make Image List](ports-16.md#node-155) | `ImpactMakeImageList` | 0 / 1 | `IMAGE` |
| [Make List (Any)](ports-16.md#node-156) | `ImpactMakeAnyList` | 0 / 1 | `*` |
| [Make Mask Batch](ports-16.md#node-157) | `ImpactMakeMaskBatch` | 0 / 1 | `MASK` |
| [Make Mask List](ports-16.md#node-158) | `ImpactMakeMaskList` | 1 / 0 | `MASK` |
| [Picker (SEGS)](ports-16.md#node-159) | `ImpactSEGSPicker` | 2 / 1 | `SEGS` |
| [Preview Bridge (Image)](ports-16.md#node-160) | `PreviewBridge` | 2 / 2 | `IMAGE` · `MASK` |
| [Preview Bridge (Latent)](ports-17.md#node-161) | `PreviewBridgeLatent` | 3 / 3 | `LATENT` · `MASK` |
| [PreviewDetailerHookProvider](ports-17.md#node-162) | `PreviewDetailerHookProvider` | 1 / 0 | `DETAILER_HOOK` · `UPSCALER_HOOK` |
| [Reencode Latent](ports-17.md#node-163) | `ReencodeLatent` | 5 / 1 | `LATENT` |
| [Reencode Latent (pipe)](ports-17.md#node-164) | `ReencodeLatentPipe` | 4 / 0 | `LATENT` |
| [Remove Image from SEGS](ports-17.md#node-165) | `RemoveImageFromSEGS` | 1 / 0 | `SEGS` |
| [Remove Noise Mask](ports-17.md#node-166) | `RemoveNoiseMask` | 1 / 0 | `LATENT` |
| [ScaleBy BBOX (SEG\_ELT)](ports-17.md#node-167) | `ImpactScaleBy_BBOX_SEG_ELT` | 2 / 0 | `SEG_ELT` |
| [SEGS Assign (label)](ports-17.md#node-168) | `ImpactSEGSLabelAssign` | 2 / 0 | `SEGS` |
| [SEGS Concat](ports-17.md#node-169) | `ImpactSEGSConcat` | 1 / 0 | `SEGS` |
| [SEGS Filter (intersection)](ports-17.md#node-170) | `ImpactSEGSIntersectionFilter` | 3 / 0 | `SEGS` |
| [SEGS Filter (label)](ports-18.md#node-171) | `ImpactSEGSLabelFilter` | 3 / 0 | `SEGS` |
| [SEGS Filter (non max suppression)](ports-18.md#node-172) | `ImpactSEGSNMSFilter` | 2 / 0 | `SEGS` |
| [SEGS Filter (ordered)](ports-18.md#node-173) | `ImpactSEGSOrderedFilter` | 5 / 0 | `SEGS` |
| [SEGS Filter (range)](ports-18.md#node-174) | `ImpactSEGSRangeFilter` | 5 / 0 | `SEGS` |
| [SEGS Merge](ports-18.md#node-175) | `ImpactSEGSMerge` | 1 / 0 | `SEGS` |
| [SEGS to Mask Batch](ports-18.md#node-176) | `ImpactSEGSToMaskBatch` | 1 / 0 | `MASK` |
| [SEGS to Mask List](ports-18.md#node-177) | `ImpactSEGSToMaskList` | 1 / 0 | `MASK` |
| [SEGSLabelFilterDetailerHookProvider](ports-18.md#node-178) | `SEGSLabelFilterDetailerHookProvider` | 3 / 0 | `DETAILER_HOOK` |
| [SEGSOrderedFilterDetailerHookProvider](ports-18.md#node-179) | `SEGSOrderedFilterDetailerHookProvider` | 4 / 0 | `DETAILER_HOOK` |
| [SEGSPreview](ports-18.md#node-180) | `SEGSPreview` | 3 / 1 | `IMAGE` |
| [SEGSPreview (CNET Image)](ports-19.md#node-181) | `SEGSPreviewCNet` | 1 / 0 | `IMAGE` |
| [SEGSRangeFilterDetailerHookProvider](ports-19.md#node-182) | `SEGSRangeFilterDetailerHookProvider` | 4 / 0 | `DETAILER_HOOK` |
| [SEGSToImageList](ports-19.md#node-183) | `SEGSToImageList` | 1 / 1 | `IMAGE` |
| [Select Nth Item (Any list)](ports-19.md#node-184) | `ImpactSelectNthItemOfAnyList` | 2 / 0 | `*` |
| [Set Default Image for SEGS](ports-19.md#node-185) | `SetDefaultImageForSEGS` | 3 / 0 | `SEGS` |
| [String List to String](ports-19.md#node-186) | `StringListToString` | 2 / 0 | `STRING` |
| [String Selector](ports-19.md#node-187) | `ImpactStringSelector` | 3 / 0 | `STRING` |
| [Switch (Any)](ports-19.md#node-188) | `ImpactSwitch` | 2 / 1 | `*` · `STRING` · `INT` |
| [Switch (images, mask)](ports-19.md#node-189) | `ImageMaskSwitch` | 2 / 7 | `IMAGE` · `MASK` |
| [Switch (latent/legacy)](ports-19.md#node-190) | `LatentSwitch` | 2 / 1 | `*` · `STRING` · `INT` |
| [Switch (SEGS/legacy)](ports-20.md#node-191) | `SEGSSwitch` | 2 / 1 | `*` · `STRING` · `INT` |
| [Wildcard Prompt from String](ports-20.md#node-192) | `WildcardPromptFromString` | 6 / 0 | `STRING` |

<a name="group-16"></a>

### ImpactPack/__for_testing

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [Make Tile SEGS](ports-20.md#node-193) | `ImpactMakeTileSEGS` | 7 / 2 | `SEGS` |

<a name="group-17"></a>

### ImpactPack/sampling

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [GITSScheduler Func Provider](ports-20.md#node-194) | `GITSSchedulerFuncProvider` | 2 / 0 | `SCHEDULER_FUNC` |
| [KSampler (Advanced/pipe)](ports-20.md#node-195) | `ImpactKSamplerAdvancedBasicPipe` | 11 / 1 | `BASIC_PIPE` · `LATENT` · `VAE` |
| [KSampler (pipe)](ports-20.md#node-196) | `ImpactKSamplerBasicPipe` | 8 / 1 | `BASIC_PIPE` · `LATENT` · `VAE` |
| [Negative Cond Placeholder](ports-20.md#node-197) | `ImpactNegativeConditioningPlaceholder` | 0 / 0 | `CONDITIONING` |
