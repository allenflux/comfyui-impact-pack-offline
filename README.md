<h1 align="center"><img width="100%" src="docs-cn/art/header.svg" alt="Impact Pack · 将画面拆成独立区域并逐一精修"></h1>

<p align="center"><a href="#catalog"><img src="docs-cn/art/catalog.svg" alt="节点索引" width="144"></a>　<a href="#install"><img src="docs-cn/art/setup.svg" alt="安装指南" width="144"></a>　<a href="https://github.com/allenflux/comfyui-workflow-checks/blob/main/workflows/046-impact-add-masks.json"><img src="docs-cn/art/example.svg" alt="示例工作流" width="144"></a></p>

用检测器将画面中的对象拆成可分别处理的 SEGS 区域，再按区域应用蒙版、提示词和细节修复。适合只重绘人脸或局部物体，保留周围构图。

## 使用示例

![检测画面中的目标 → 拆分为独立区域 → 逐区设置重绘条件 → 合成局部精修结果](docs-cn/art/workflow.svg)

<a name="install"></a>

## 安装与定位

接口参考版本 **8.28.8**　·　**197** 个节点　·　部署基线 **Linux x86_64 / Python 3.12 / ComfyUI 0.48.1**

配置好对应的 Registry 后，执行以下命令。`--no-deps` 会跳过依赖安装，运行时使用镜像和包内提供的依赖。

```bash
comfy node install comfyui-impact-pack-offline@8.28.8 --mode local --no-deps --exit-on-fail
```

重启 ComfyUI 后，在画布上双击并搜索 **ONNXDetectorProvider**。导入 API 工作流时，用下表中的 `class_type` 核对节点标识。

<a name="catalog"></a>

## 节点索引

点击节点名查看接线图。实线表示必填输入或输出，虚线表示可选输入。`COMBO` 表示下拉选择。端口较多时，图中每组展示前四项，完整顺序见图下方的表格。

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [ONNXDetectorProvider](docs-cn/ports-01.md#node-1) | `ONNXDetectorProvider` | 1 / 0 | `BBOX_DETECTOR` |
| [SAMLoader (Impact)](docs-cn/ports-01.md#node-2) | `SAMLoader` | 2 / 0 | `SAM_MODEL` |
| [ImpactDummyInput](docs-cn/ports-01.md#node-3) | `ImpactDummyInput` | 0 / 0 | `*` |
| [ImpactLogger](docs-cn/ports-01.md#node-4) | `ImpactLogger` | 2 / 0 | 执行终点 |
| [CoreMLDetailerHookProvider](docs-cn/ports-01.md#node-5) | `CoreMLDetailerHookProvider` | 1 / 0 | `DETAILER_HOOK` |
| [CustomSamplerDetailerHookProvider](docs-cn/ports-01.md#node-6) | `CustomSamplerDetailerHookProvider` | 1 / 0 | `DETAILER_HOOK` |
| [DenoiseSchedulerDetailerHookProvider](docs-cn/ports-01.md#node-7) | `DenoiseSchedulerDetailerHookProvider` | 2 / 0 | `DETAILER_HOOK` |
| [Detailer (SEGS)](docs-cn/ports-01.md#node-8) | `DetailerForEach` | 21 / 6 | `IMAGE` |
| [Detailer (SEGS) with auto retry](docs-cn/ports-01.md#node-9) | `DetailerForEachAutoRetry` | 22 / 6 | `IMAGE` |
| [Detailer (SEGS/pipe)](docs-cn/ports-01.md#node-10) | `DetailerForEachPipe` | 18 / 7 | `IMAGE` · `SEGS` · `BASIC_PIPE` |
| [Detailer For Video (SEGS/pipe)](docs-cn/ports-02.md#node-11) | `DetailerForEachPipeForAnimateDiff` | 14 / 4 | `IMAGE` · `SEGS` · `BASIC_PIPE` |
| [DetailerDebug (SEGS)](docs-cn/ports-02.md#node-12) | `DetailerForEachDebug` | 21 / 6 | `IMAGE` |
| [DetailerDebug (SEGS/pipe)](docs-cn/ports-02.md#node-13) | `DetailerForEachDebugPipe` | 18 / 7 | `IMAGE` · `SEGS` · `BASIC_PIPE` |
| [MaskDetailer (pipe)](docs-cn/ports-02.md#node-14) | `MaskDetailerPipe` | 19 / 7 | `IMAGE` · `BASIC_PIPE` |
| [NoiseInjectionDetailerHookProvider](docs-cn/ports-02.md#node-15) | `NoiseInjectionDetailerHookProvider` | 5 / 0 | `DETAILER_HOOK` |
| [SEGSDetailer](docs-cn/ports-02.md#node-16) | `SEGSDetailer` | 17 / 4 | `SEGS` · `IMAGE` |
| [SEGSDetailer For Video (SEGS/pipe)](docs-cn/ports-02.md#node-17) | `SEGSDetailerForAnimateDiff` | 13 / 3 | `SEGS` · `IMAGE` |
| [SEGSPaste](docs-cn/ports-02.md#node-18) | `SEGSPaste` | 4 / 1 | `IMAGE` |
| [UnsamplerDetailerHookProvider](docs-cn/ports-02.md#node-19) | `UnsamplerDetailerHookProvider` | 11 / 0 | `DETAILER_HOOK` |
| [VariationNoiseDetailerHookProvider](docs-cn/ports-02.md#node-20) | `VariationNoiseDetailerHookProvider` | 2 / 0 | `DETAILER_HOOK` |
| [BBOX Detector (combined)](docs-cn/ports-03.md#node-21) | `BboxDetectorCombined_v2` | 4 / 0 | `MASK` |
| [BBOX Detector (SEGS)](docs-cn/ports-03.md#node-22) | `BboxDetectorSEGS` | 7 / 1 | `SEGS` |
| [ONNX Detector (SEGS/legacy) - use BBOXDetector](docs-cn/ports-03.md#node-23) | `ONNXDetectorSEGS` | 7 / 1 | `SEGS` |
| [SAM2 Video Detector (SEGS)](docs-cn/ports-03.md#node-24) | `ImpactSAM2VideoDetectorSEGS` | 7 / 0 | `SEGS` |
| [SAMDetector (combined)](docs-cn/ports-03.md#node-25) | `SAMDetectorCombined` | 9 / 0 | `MASK` |
| [SAMDetector (segmented)](docs-cn/ports-03.md#node-26) | `SAMDetectorSegmented` | 9 / 0 | `MASK` |
| [SEGM Detector (combined)](docs-cn/ports-03.md#node-27) | `SegmDetectorCombined_v2` | 4 / 0 | `MASK` |
| [SEGM Detector (SEGS)](docs-cn/ports-03.md#node-28) | `SegmDetectorSEGS` | 7 / 1 | `SEGS` |
| [Simple Detector (SEGS)](docs-cn/ports-03.md#node-29) | `ImpactSimpleDetectorSEGS` | 10 / 3 | `SEGS` |
| [Simple Detector (SEGS/pipe)](docs-cn/ports-03.md#node-30) | `ImpactSimpleDetectorSEGSPipe` | 10 / 1 | `SEGS` |
| [Simple Detector for Video (SEGS)](docs-cn/ports-04.md#node-31) | `ImpactSimpleDetectorSEGS_for_AD` | 10 / 4 | `SEGS` |
| [HF Transformers Classifier Provider](docs-cn/ports-04.md#node-32) | `ImpactHFTransformersClassifierProvider` | 3 / 0 | `TRANSFORMERS_CLASSIFIER` |
| [SEGS Classify](docs-cn/ports-04.md#node-33) | `ImpactSEGSClassify` | 4 / 1 | `SEGS` · `STRING` |
| [Control Bridge](docs-cn/ports-04.md#node-34) | `ImpactControlBridge` | 3 / 0 | `*` |
| [ImpactBoolean](docs-cn/ports-04.md#node-35) | `ImpactBoolean` | 1 / 0 | `BOOLEAN` |
| [ImpactCompare](docs-cn/ports-04.md#node-36) | `ImpactCompare` | 3 / 0 | `BOOLEAN` |
| [ImpactConditionalBranch](docs-cn/ports-04.md#node-37) | `ImpactConditionalBranch` | 3 / 0 | `*` |
| [ImpactConditionalBranchSelMode](docs-cn/ports-04.md#node-38) | `ImpactConditionalBranchSelMode` | 1 / 2 | `*` |
| [ImpactConditionalStopIteration](docs-cn/ports-04.md#node-39) | `ImpactConditionalStopIteration` | 1 / 0 | 执行终点 |
| [ImpactConvertDataType](docs-cn/ports-04.md#node-40) | `ImpactConvertDataType` | 1 / 0 | `STRING` · `FLOAT` · `INT` … |
| [ImpactFloat](docs-cn/ports-05.md#node-41) | `ImpactFloat` | 1 / 0 | `FLOAT` |
| [ImpactIfNone](docs-cn/ports-05.md#node-42) | `ImpactIfNone` | 0 / 2 | `*` · `BOOLEAN` |
| [ImpactInt](docs-cn/ports-05.md#node-43) | `ImpactInt` | 1 / 0 | `INT` |
| [ImpactLogicalOperators](docs-cn/ports-05.md#node-44) | `ImpactLogicalOperators` | 3 / 0 | `BOOLEAN` |
| [ImpactNeg](docs-cn/ports-05.md#node-45) | `ImpactNeg` | 1 / 0 | `BOOLEAN` |
| [ImpactValueReceiver](docs-cn/ports-05.md#node-46) | `ImpactValueReceiver` | 3 / 0 | `*` |
| [ImpactValueSender](docs-cn/ports-05.md#node-47) | `ImpactValueSender` | 2 / 1 | `*` |
| [SEGS isn&#x27;t Empty](docs-cn/ports-05.md#node-48) | `ImpactIsNotEmptySEGS` | 1 / 0 | `BOOLEAN` |
| [ImpactImageInfo](docs-cn/ports-05.md#node-49) | `ImpactImageInfo` | 1 / 0 | `INT` |
| [ImpactLatentInfo](docs-cn/ports-05.md#node-50) | `ImpactLatentInfo` | 1 / 0 | `INT` |
| [ImpactMinMax](docs-cn/ports-06.md#node-51) | `ImpactMinMax` | 3 / 0 | `INT` |
| [Queue Trigger](docs-cn/ports-06.md#node-52) | `ImpactQueueTrigger` | 2 / 0 | `*` |
| [Queue Trigger (Countdown)](docs-cn/ports-06.md#node-53) | `ImpactQueueTriggerCountdown` | 3 / 1 | `*` · `INT` |
| [Remote Boolean (on prompt)](docs-cn/ports-06.md#node-54) | `ImpactRemoteBoolean` | 3 / 0 | 执行终点 |
| [Remote Int (on prompt)](docs-cn/ports-06.md#node-55) | `ImpactRemoteInt` | 3 / 0 | 执行终点 |
| [Set Mute State](docs-cn/ports-06.md#node-56) | `ImpactNodeSetMuteState` | 3 / 0 | `*` |
| [Set Widget Value](docs-cn/ports-06.md#node-57) | `ImpactSetWidgetValue` | 3 / 4 | `*` |
| [Sleep](docs-cn/ports-06.md#node-58) | `ImpactSleep` | 2 / 0 | `*` |
| [Flatten Mask Batch](docs-cn/ports-06.md#node-59) | `ImpactFlattenMask` | 1 / 0 | `MASK` |
| [Image List to Image Batch](docs-cn/ports-06.md#node-60) | `ImageListToImageBatch` | 1 / 0 | `IMAGE` |
| [Mask Batch to Mask List](docs-cn/ports-07.md#node-61) | `MasksToMaskList` | 0 / 1 | `MASK` |
| [Mask List to Mask Batch](docs-cn/ports-07.md#node-62) | `MaskListToMaskBatch` | 1 / 0 | `MASK` |
| [Mask Rect Area](docs-cn/ports-07.md#node-63) | `MaskRectArea` | 5 / 0 | `MASK` |
| [Mask Rect Area (Advanced)](docs-cn/ports-07.md#node-64) | `MaskRectAreaAdvanced` | 7 / 0 | `MASK` |
| [MASK to SEGS](docs-cn/ports-07.md#node-65) | `MaskToSEGS` | 6 / 0 | `SEGS` |
| [MASK to SEGS for Video](docs-cn/ports-07.md#node-66) | `MaskToSEGS_for_AnimateDiff` | 6 / 0 | `SEGS` |
| [MediaPipe FaceMesh to SEGS](docs-cn/ports-07.md#node-67) | `MediaPipeFaceMeshToSEGS` | 14 / 0 | `SEGS` |
| [Pixelwise(MASK &amp; MASK)](docs-cn/ports-07.md#node-68) | `BitwiseAndMask` | 2 / 0 | `MASK` |
| [Pixelwise(MASK + MASK)](docs-cn/ports-07.md#node-69) | `AddMask` | 2 / 0 | `MASK` |
| [Pixelwise(MASK - MASK)](docs-cn/ports-07.md#node-70) | `SubtractMask` | 2 / 0 | `MASK` |
| [Pixelwise(SEGS &amp; MASK)](docs-cn/ports-08.md#node-71) | `ImpactSegsAndMask` | 2 / 0 | `SEGS` |
| [Pixelwise(SEGS &amp; MASKS ForEach)](docs-cn/ports-08.md#node-72) | `ImpactSegsAndMaskForEach` | 2 / 0 | `SEGS` |
| [Pixelwise(SEGS &amp; SEGS)](docs-cn/ports-08.md#node-73) | `BitwiseAndMaskForEach` | 2 / 0 | `SEGS` |
| [Pixelwise(SEGS - SEGS)](docs-cn/ports-08.md#node-74) | `SubtractMaskForEach` | 2 / 0 | `SEGS` |
| [SEGS to MASK (combined)](docs-cn/ports-08.md#node-75) | `SegsToCombinedMask` | 1 / 0 | `MASK` |
| [ToBinaryMask](docs-cn/ports-08.md#node-76) | `ToBinaryMask` | 2 / 0 | `MASK` |
| [Any PIPE -&gt; BasicPipe](docs-cn/ports-08.md#node-77) | `AnyPipeToBasic` | 1 / 0 | `BASIC_PIPE` |
| [BasicPipe -&gt; DetailerPipe](docs-cn/ports-08.md#node-78) | `BasicPipeToDetailerPipe` | 5 / 3 | `DETAILER_PIPE` |
| [BasicPipe -&gt; DetailerPipe (SDXL)](docs-cn/ports-08.md#node-79) | `BasicPipeToDetailerPipeSDXL` | 6 / 3 | `DETAILER_PIPE` |
| [DetailerPipe -&gt; BasicPipe](docs-cn/ports-08.md#node-80) | `DetailerPipeToBasicPipe` | 1 / 0 | `BASIC_PIPE` |
| [Edit BasicPipe](docs-cn/ports-09.md#node-81) | `EditBasicPipe` | 1 / 5 | `BASIC_PIPE` |
| [Edit DetailerPipe](docs-cn/ports-09.md#node-82) | `EditDetailerPipe` | 4 / 9 | `DETAILER_PIPE` |
| [Edit DetailerPipe (SDXL)](docs-cn/ports-09.md#node-83) | `EditDetailerPipeSDXL` | 4 / 13 | `DETAILER_PIPE` |
| [FromBasicPipe](docs-cn/ports-09.md#node-84) | `FromBasicPipe` | 1 / 0 | `MODEL` · `CLIP` · `VAE` … |
| [FromBasicPipe\_v2](docs-cn/ports-09.md#node-85) | `FromBasicPipe_v2` | 1 / 0 | `BASIC_PIPE` · `MODEL` · `CLIP` … |
| [FromDetailer (SDXL/pipe)](docs-cn/ports-09.md#node-86) | `FromDetailerPipeSDXL` | 1 / 0 | `DETAILER_PIPE` · `MODEL` · `CLIP` … |
| [FromDetailerPipe](docs-cn/ports-09.md#node-87) | `FromDetailerPipe` | 1 / 0 | `MODEL` · `CLIP` · `VAE` … |
| [FromDetailerPipe\_v2](docs-cn/ports-09.md#node-88) | `FromDetailerPipe_v2` | 1 / 0 | `DETAILER_PIPE` · `MODEL` · `CLIP` … |
| [ToBasicPipe](docs-cn/ports-09.md#node-89) | `ToBasicPipe` | 5 / 0 | `BASIC_PIPE` |
| [ToDetailerPipe](docs-cn/ports-09.md#node-90) | `ToDetailerPipe` | 9 / 3 | `DETAILER_PIPE` |
| [ToDetailerPipeSDXL](docs-cn/ports-10.md#node-91) | `ToDetailerPipeSDXL` | 13 / 3 | `DETAILER_PIPE` |
| [ImpactWildcardEncode](docs-cn/ports-10.md#node-92) | `ImpactWildcardEncode` | 8 / 0 | `MODEL` · `CLIP` · `CONDITIONING` … |
| [ImpactWildcardProcessor](docs-cn/ports-10.md#node-93) | `ImpactWildcardProcessor` | 5 / 0 | `STRING` |
| [CombineRegionalPrompts](docs-cn/ports-10.md#node-94) | `CombineRegionalPrompts` | 1 / 0 | `REGIONAL_PROMPTS` |
| [RegionalPrompt](docs-cn/ports-10.md#node-95) | `RegionalPrompt` | 2 / 3 | `REGIONAL_PROMPTS` |
| [RegionalSampler](docs-cn/ports-10.md#node-96) | `RegionalSampler` | 14 / 0 | `LATENT` |
| [RegionalSamplerAdvanced](docs-cn/ports-10.md#node-97) | `RegionalSamplerAdvanced` | 14 / 0 | `LATENT` |
| [KSamplerAdvancedProvider](docs-cn/ports-10.md#node-98) | `KSamplerAdvancedProvider` | 5 / 2 | `KSAMPLER_ADVANCED` |
| [KSamplerProvider](docs-cn/ports-10.md#node-99) | `KSamplerProvider` | 7 / 1 | `KSAMPLER` |
| [TiledKSamplerProvider](docs-cn/ports-10.md#node-100) | `TiledKSamplerProvider` | 10 / 0 | `KSAMPLER` |
| [TwoAdvancedSamplersForMask](docs-cn/ports-11.md#node-101) | `TwoAdvancedSamplersForMask` | 8 / 0 | `LATENT` |
| [TwoSamplersForMask](docs-cn/ports-11.md#node-102) | `TwoSamplersForMask` | 4 / 0 | `LATENT` |
| [FaceDetailer](docs-cn/ports-11.md#node-103) | `FaceDetailer` | 31 / 8 | `IMAGE` · `MASK` · `DETAILER_PIPE` |
| [FaceDetailer (pipe)](docs-cn/ports-11.md#node-104) | `FaceDetailerPipe` | 26 / 5 | `IMAGE` · `MASK` · `DETAILER_PIPE` |
| [CfgScheduleHookProvider](docs-cn/ports-11.md#node-105) | `CfgScheduleHookProvider` | 2 / 0 | `PK_HOOK` |
| [DenoiseScheduleHookProvider](docs-cn/ports-11.md#node-106) | `DenoiseScheduleHookProvider` | 2 / 0 | `PK_HOOK` |
| [DetailerHookCombine](docs-cn/ports-11.md#node-107) | `DetailerHookCombine` | 2 / 0 | `DETAILER_HOOK` |
| [Iterative Upscale (Image)](docs-cn/ports-11.md#node-108) | `IterativeImageUpscale` | 8 / 0 | `IMAGE` |
| [Iterative Upscale (Latent/on Pixel Space)](docs-cn/ports-11.md#node-109) | `IterativeLatentUpscale` | 7 / 0 | `LATENT` · `VAE` |
| [Latent Scale (on Pixel Space)](docs-cn/ports-11.md#node-110) | `LatentPixelScale` | 5 / 1 | `LATENT` · `IMAGE` |
| [NoiseInjectionHookProvider](docs-cn/ports-12.md#node-111) | `NoiseInjectionHookProvider` | 5 / 0 | `PK_HOOK` |
| [PixelKSampleHookCombine](docs-cn/ports-12.md#node-112) | `PixelKSampleHookCombine` | 2 / 0 | `PK_HOOK` |
| [PixelKSampleUpscalerProvider](docs-cn/ports-12.md#node-113) | `PixelKSampleUpscalerProvider` | 13 / 3 | `UPSCALER` |
| [PixelKSampleUpscalerProviderPipe](docs-cn/ports-12.md#node-114) | `PixelKSampleUpscalerProviderPipe` | 10 / 5 | `UPSCALER` |
| [PixelTiledKSampleUpscalerProvider](docs-cn/ports-12.md#node-115) | `PixelTiledKSampleUpscalerProvider` | 14 / 5 | `UPSCALER` |
| [PixelTiledKSampleUpscalerProviderPipe](docs-cn/ports-12.md#node-116) | `PixelTiledKSampleUpscalerProviderPipe` | 11 / 4 | `UPSCALER` |
| [StepsScheduleHookProvider](docs-cn/ports-12.md#node-117) | `StepsScheduleHookProvider` | 2 / 0 | `PK_HOOK` |
| [TwoSamplersForMask Upscaler Provider](docs-cn/ports-12.md#node-118) | `TwoSamplersForMaskUpscalerProvider` | 8 / 5 | `UPSCALER` |
| [TwoSamplersForMask Upscaler Provider (pipe)](docs-cn/ports-12.md#node-119) | `TwoSamplersForMaskUpscalerProviderPipe` | 8 / 5 | `UPSCALER` |
| [UnsamplerHookProvider](docs-cn/ports-12.md#node-120) | `UnsamplerHookProvider` | 11 / 0 | `PK_HOOK` |
| [Upscaler (SEGS)](docs-cn/ports-13.md#node-121) | `SEGSUpscaler` | 20 / 3 | `IMAGE` |
| [Upscaler (SEGS/pipe)](docs-cn/ports-13.md#node-122) | `SEGSUpscalerPipe` | 16 / 3 | `IMAGE` |
| [Assemble (SEGS)](docs-cn/ports-13.md#node-123) | `ImpactAssembleSEGS` | 2 / 0 | `SEGS` |
| [BlackPatchRetryHookProvider](docs-cn/ports-13.md#node-124) | `BlackPatchRetryHookProvider` | 2 / 0 | `DETAILER_HOOK` |
| [CLIPSegDetectorProvider](docs-cn/ports-13.md#node-125) | `CLIPSegDetectorProvider` | 4 / 0 | `BBOX_DETECTOR` |
| [Combine Conditionings](docs-cn/ports-13.md#node-126) | `ImpactCombineConditionings` | 1 / 0 | `CONDITIONING` |
| [Concat Conditionings](docs-cn/ports-13.md#node-127) | `ImpactConcatConditionings` | 1 / 0 | `CONDITIONING` |
| [ControlNetApply (SEGS)](docs-cn/ports-13.md#node-128) | `ImpactControlNetApplyAdvancedSEGS` | 5 / 3 | `SEGS` |
| [ControlNetApply (SEGS) - DEPRECATED](docs-cn/ports-13.md#node-129) | `ImpactControlNetApplySEGS` | 3 / 2 | `SEGS` |
| [Count Elts in SEGS](docs-cn/ports-13.md#node-130) | `ImpactCount_Elts_in_SEGS` | 1 / 0 | `INT` |
| [Decompose (SEGS)](docs-cn/ports-14.md#node-131) | `ImpactDecomposeSEGS` | 1 / 0 | `SEGS_HEADER` · `SEG_ELT` |
| [Dilate Mask](docs-cn/ports-14.md#node-132) | `ImpactDilateMask` | 2 / 0 | `MASK` |
| [Dilate Mask (SEG\_ELT)](docs-cn/ports-14.md#node-133) | `ImpactDilate_Mask_SEG_ELT` | 2 / 0 | `SEG_ELT` |
| [Dilate Mask (SEGS)](docs-cn/ports-14.md#node-134) | `ImpactDilateMaskInSEGS` | 2 / 0 | `SEGS` |
| [Edit SEG\_ELT](docs-cn/ports-14.md#node-135) | `ImpactEdit_SEG_ELT` | 1 / 7 | `SEG_ELT` |
| [EmptySegs](docs-cn/ports-14.md#node-136) | `EmptySegs` | 0 / 0 | `SEGS` |
| [Execution Order Controller](docs-cn/ports-14.md#node-137) | `ImpactExecutionOrderController` | 2 / 0 | `*` |
| [From SEG\_ELT](docs-cn/ports-14.md#node-138) | `ImpactFrom_SEG_ELT` | 1 / 0 | `SEG_ELT` · `IMAGE` · `MASK` … |
| [From SEG\_ELT bbox](docs-cn/ports-14.md#node-139) | `ImpactFrom_SEG_ELT_bbox` | 1 / 0 | `INT` |
| [From SEG\_ELT crop\_region](docs-cn/ports-14.md#node-140) | `ImpactFrom_SEG_ELT_crop_region` | 1 / 0 | `INT` |
| [Gaussian Blur Mask](docs-cn/ports-15.md#node-141) | `ImpactGaussianBlurMask` | 3 / 0 | `MASK` |
| [Gaussian Blur Mask (SEGS)](docs-cn/ports-15.md#node-142) | `ImpactGaussianBlurMaskInSEGS` | 3 / 0 | `SEGS` |
| [Image Batch to Image List](docs-cn/ports-15.md#node-143) | `ImpactImageBatchToImageList` | 1 / 0 | `IMAGE` |
| [Image Receiver](docs-cn/ports-15.md#node-144) | `ImageReceiver` | 5 / 0 | `IMAGE` · `MASK` |
| [Image Sender](docs-cn/ports-15.md#node-145) | `ImageSender` | 3 / 0 | `IMAGE` |
| [Impact Scheduler Adapter](docs-cn/ports-15.md#node-146) | `ImpactSchedulerAdapter` | 2 / 0 | `COMBO` |
| [ImpactControlNetClearSEGS](docs-cn/ports-15.md#node-147) | `ImpactControlNetClearSEGS` | 1 / 0 | `SEGS` |
| [Inversed Switch (Any)](docs-cn/ports-15.md#node-148) | `ImpactInversedSwitch` | 2 / 1 | `*` |
| [IPAdapterApply (SEGS)](docs-cn/ports-15.md#node-149) | `ImpactIPAdapterApplySEGS` | 12 / 2 | `SEGS` |
| [LamaRemoverDetailerHookProvider](docs-cn/ports-15.md#node-150) | `LamaRemoverDetailerHookProvider` | 3 / 0 | `DETAILER_HOOK` |
| [LatentReceiver](docs-cn/ports-16.md#node-151) | `LatentReceiver` | 3 / 0 | `LATENT` |
| [LatentSender](docs-cn/ports-16.md#node-152) | `LatentSender` | 4 / 0 | 执行终点 |
| [List Bridge](docs-cn/ports-16.md#node-153) | `ImpactListBridge` | 1 / 0 | `*` |
| [Make Image Batch](docs-cn/ports-16.md#node-154) | `ImpactMakeImageBatch` | 0 / 1 | `IMAGE` |
| [Make Image List](docs-cn/ports-16.md#node-155) | `ImpactMakeImageList` | 0 / 1 | `IMAGE` |
| [Make List (Any)](docs-cn/ports-16.md#node-156) | `ImpactMakeAnyList` | 0 / 1 | `*` |
| [Make Mask Batch](docs-cn/ports-16.md#node-157) | `ImpactMakeMaskBatch` | 0 / 1 | `MASK` |
| [Make Mask List](docs-cn/ports-16.md#node-158) | `ImpactMakeMaskList` | 1 / 0 | `MASK` |
| [Picker (SEGS)](docs-cn/ports-16.md#node-159) | `ImpactSEGSPicker` | 2 / 1 | `SEGS` |
| [Preview Bridge (Image)](docs-cn/ports-16.md#node-160) | `PreviewBridge` | 2 / 2 | `IMAGE` · `MASK` |
| [Preview Bridge (Latent)](docs-cn/ports-17.md#node-161) | `PreviewBridgeLatent` | 3 / 3 | `LATENT` · `MASK` |
| [PreviewDetailerHookProvider](docs-cn/ports-17.md#node-162) | `PreviewDetailerHookProvider` | 1 / 0 | `DETAILER_HOOK` · `UPSCALER_HOOK` |
| [Reencode Latent](docs-cn/ports-17.md#node-163) | `ReencodeLatent` | 5 / 1 | `LATENT` |
| [Reencode Latent (pipe)](docs-cn/ports-17.md#node-164) | `ReencodeLatentPipe` | 4 / 0 | `LATENT` |
| [Remove Image from SEGS](docs-cn/ports-17.md#node-165) | `RemoveImageFromSEGS` | 1 / 0 | `SEGS` |
| [Remove Noise Mask](docs-cn/ports-17.md#node-166) | `RemoveNoiseMask` | 1 / 0 | `LATENT` |
| [ScaleBy BBOX (SEG\_ELT)](docs-cn/ports-17.md#node-167) | `ImpactScaleBy_BBOX_SEG_ELT` | 2 / 0 | `SEG_ELT` |
| [SEGS Assign (label)](docs-cn/ports-17.md#node-168) | `ImpactSEGSLabelAssign` | 2 / 0 | `SEGS` |
| [SEGS Concat](docs-cn/ports-17.md#node-169) | `ImpactSEGSConcat` | 1 / 0 | `SEGS` |
| [SEGS Filter (intersection)](docs-cn/ports-17.md#node-170) | `ImpactSEGSIntersectionFilter` | 3 / 0 | `SEGS` |
| [SEGS Filter (label)](docs-cn/ports-18.md#node-171) | `ImpactSEGSLabelFilter` | 3 / 0 | `SEGS` |
| [SEGS Filter (non max suppression)](docs-cn/ports-18.md#node-172) | `ImpactSEGSNMSFilter` | 2 / 0 | `SEGS` |
| [SEGS Filter (ordered)](docs-cn/ports-18.md#node-173) | `ImpactSEGSOrderedFilter` | 5 / 0 | `SEGS` |
| [SEGS Filter (range)](docs-cn/ports-18.md#node-174) | `ImpactSEGSRangeFilter` | 5 / 0 | `SEGS` |
| [SEGS Merge](docs-cn/ports-18.md#node-175) | `ImpactSEGSMerge` | 1 / 0 | `SEGS` |
| [SEGS to Mask Batch](docs-cn/ports-18.md#node-176) | `ImpactSEGSToMaskBatch` | 1 / 0 | `MASK` |
| [SEGS to Mask List](docs-cn/ports-18.md#node-177) | `ImpactSEGSToMaskList` | 1 / 0 | `MASK` |
| [SEGSLabelFilterDetailerHookProvider](docs-cn/ports-18.md#node-178) | `SEGSLabelFilterDetailerHookProvider` | 3 / 0 | `DETAILER_HOOK` |
| [SEGSOrderedFilterDetailerHookProvider](docs-cn/ports-18.md#node-179) | `SEGSOrderedFilterDetailerHookProvider` | 4 / 0 | `DETAILER_HOOK` |
| [SEGSPreview](docs-cn/ports-18.md#node-180) | `SEGSPreview` | 3 / 1 | `IMAGE` |
| [SEGSPreview (CNET Image)](docs-cn/ports-19.md#node-181) | `SEGSPreviewCNet` | 1 / 0 | `IMAGE` |
| [SEGSRangeFilterDetailerHookProvider](docs-cn/ports-19.md#node-182) | `SEGSRangeFilterDetailerHookProvider` | 4 / 0 | `DETAILER_HOOK` |
| [SEGSToImageList](docs-cn/ports-19.md#node-183) | `SEGSToImageList` | 1 / 1 | `IMAGE` |
| [Select Nth Item (Any list)](docs-cn/ports-19.md#node-184) | `ImpactSelectNthItemOfAnyList` | 2 / 0 | `*` |
| [Set Default Image for SEGS](docs-cn/ports-19.md#node-185) | `SetDefaultImageForSEGS` | 3 / 0 | `SEGS` |
| [String List to String](docs-cn/ports-19.md#node-186) | `StringListToString` | 2 / 0 | `STRING` |
| [String Selector](docs-cn/ports-19.md#node-187) | `ImpactStringSelector` | 3 / 0 | `STRING` |
| [Switch (Any)](docs-cn/ports-19.md#node-188) | `ImpactSwitch` | 2 / 1 | `*` · `STRING` · `INT` |
| [Switch (images, mask)](docs-cn/ports-19.md#node-189) | `ImageMaskSwitch` | 2 / 7 | `IMAGE` · `MASK` |
| [Switch (latent/legacy)](docs-cn/ports-19.md#node-190) | `LatentSwitch` | 2 / 1 | `*` · `STRING` · `INT` |
| [Switch (SEGS/legacy)](docs-cn/ports-20.md#node-191) | `SEGSSwitch` | 2 / 1 | `*` · `STRING` · `INT` |
| [Wildcard Prompt from String](docs-cn/ports-20.md#node-192) | `WildcardPromptFromString` | 6 / 0 | `STRING` |
| [Make Tile SEGS](docs-cn/ports-20.md#node-193) | `ImpactMakeTileSEGS` | 7 / 2 | `SEGS` |
| [GITSScheduler Func Provider](docs-cn/ports-20.md#node-194) | `GITSSchedulerFuncProvider` | 2 / 0 | `SCHEDULER_FUNC` |
| [KSampler (Advanced/pipe)](docs-cn/ports-20.md#node-195) | `ImpactKSamplerAdvancedBasicPipe` | 11 / 1 | `BASIC_PIPE` · `LATENT` · `VAE` |
| [KSampler (pipe)](docs-cn/ports-20.md#node-196) | `ImpactKSamplerBasicPipe` | 8 / 1 | `BASIC_PIPE` · `LATENT` · `VAE` |
| [Negative Cond Placeholder](docs-cn/ports-20.md#node-197) | `ImpactNegativeConditioningPlaceholder` | 0 / 0 | `CONDITIONING` |

## 参考资料

[打包说明](PACKAGING.md)　 / 　[许可协议](LICENSE.txt)　 / 　[原版说明](#original)

<a name="original"></a>

## 原版说明

<details>
<summary>展开查看原有文档、来源与版本说明</summary>

# comfyui-impact-pack-offline

Offline-ready, memory-guarded repackaging of [ComfyUI-Impact-Pack](https://github.com/ltdrdata/ComfyUI-Impact-Pack) (`unknown`) for air-gapped ComfyUI deployments and memory-bounded containers.

## Offline & Stability Hardening

- **Preflight RAM/VRAM OOM protection (`_offline_memory.py`)**: Guards large (`>= 64 MiB`) tensor allocations, concatenations, upscales, and batch repeats inside ComfyUI node classes (`38` guarded call sites) via ComfyUI's `comfy.memory_management.check_cpu_allocation` (with cgroup v2/v1 fallback) and GPU free VRAM budget.
- **Zero startup/runtime pip installs**: Removed `install.py` / `requirements.txt` (`dependencies = []` in `pyproject.toml`) and neutralized `2` runtime pip call(s).
- **Offline-first model loading**: Enforced signature-safe `local_files_only=True` on `0` HuggingFace loader/download call(s) (overridable with `COMFYUI_OFFLINE_ALLOW_DOWNLOAD=1`).
- **CPU-only & headless safety**: Guarded `0` `torch.cuda.empty_cache()` call(s) and `0` top-level `PromptServer.instance` reference(s).
- **Local static assets**: all local / no remote runtime assets; stripped `0` remote `<img>` tag(s) from node descriptions.
- **Built-in offline fallbacks**: none required.


</details>
