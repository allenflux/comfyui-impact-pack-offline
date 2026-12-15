# Impact Pack

简体中文 · [English](README.en.md)

## 简介

用检测器将画面中的对象拆成可分别处理的 SEGS 区域，再按区域应用蒙版、提示词和细节修复。

**主要功能**

- 用检测框或分割蒙版生成 `SEGS` 区域
- 逐区控制重绘强度、羽化和精修次数
- 支持分块编码与解码

<details>
<summary>常用参数的可选值</summary>

- [Detailer (SEGS)](docs-cn/ports-01.md#node-8) · `scheduler`  
  `simple` · `sgm_uniform` · `karras` · `exponential` · `ddim_uniform` · `beta` · `normal` · `linear_quadratic` · `kl_optimal` · `AYS SDXL` · `AYS SD1` · `AYS SVD` · `GITS[coeff=1.2]` · `LTXV[default]` · `OSS FLUX` · `OSS Wan` · `OSS Chroma`

</details>

<a name="catalog"></a>

[查看全部 197 个节点及接线图](docs-cn/nodes.md)

## 示例

<details>
<summary>逐区精修检测到的对象</summary>

先用检测器将画面中的对象拆分为独立的 SEGS 区域，再逐区设置蒙版和重绘条件。精修人脸或局部物体后，把处理结果合回原图。

相关节点　[BBOX Detector (SEGS)](docs-cn/ports-03.md#node-22) · [Detailer (SEGS)](docs-cn/ports-01.md#node-8)

![逐区精修检测到的对象](docs-cn/art/workflow.svg)

![BBOX Detector (SEGS) 接线图](docs-cn/art/node-022.svg)

</details>

<details>
<summary>两张蒙版相加</summary>

将值为 `0.25` 和 `0.5` 的两张均匀蒙版逐像素相加，再转成图像。

示例节点　[Pixelwise(MASK + MASK)](docs-cn/ports-07.md#node-69)

![两张蒙版相加](docs-cn/art/node-069.svg)

</details>

## ComfyUI 工作流

[两张蒙版相加 · API JSON](https://github.com/allenflux/comfyui-workflow-checks/blob/main/workflows/046-impact-add-masks.json)

预览图尺寸应为 `64 × 64` 像素。

<a name="install"></a>

## 安装

先安装 [ComfyUI](https://github.com/Comfy-Org/ComfyUI) 和 `comfy-cli`，将 CLI 指向提供此版本的 Registry。

```bash
comfy node install comfyui-impact-pack-offline@8.28.8 --mode local --no-deps --exit-on-fail
```

`--no-deps` 会跳过依赖安装，运行时使用镜像和包中已有的依赖。重启 ComfyUI 后，双击画布搜索 `Detailer (SEGS)`。

参考环境为 Linux x86_64、Python 3.12 和 ComfyUI 0.48.1。

---

[打包说明](PACKAGING.md) · [许可协议](LICENSE.txt)

<a name="original"></a>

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
