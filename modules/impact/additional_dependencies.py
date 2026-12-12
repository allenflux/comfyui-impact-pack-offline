
# [comfyui-offline] 运行前内存预检与离线安全辅助加载
def _load_offline_mem_helper():
    import importlib.util as _iu, os as _os, sys as _sys
    _k = '_comfy_offline_mem_9c9c14a766'
    _m = _sys.modules.get(_k)
    if _m is None:
        _p = _os.path.normpath(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), '../..', '_offline_memory.py'))
        _sp = _iu.spec_from_file_location(_k, _p)
        _m = _iu.module_from_spec(_sp)
        _sys.modules[_k] = _m
        _sp.loader.exec_module(_m)
    return _m
_om = _load_offline_mem_helper()
import sys
import subprocess


def ensure_onnx_package():
    try:
        import onnxruntime  # noqa: F401
    except Exception:
        if "python_embeded" in sys.executable or "python_embedded" in sys.executable:
            _om.skip_runtime_pip([sys.executable, '-s', '-m', 'pip', 'install', 'onnxruntime'])
        else:
            _om.skip_runtime_pip([sys.executable, '-s', '-m', 'pip', 'install', 'onnxruntime'])
