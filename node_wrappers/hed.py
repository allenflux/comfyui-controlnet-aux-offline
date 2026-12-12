
# [comfyui-offline] 运行前内存预检与离线安全辅助加载
def _load_offline_mem_helper():
    import importlib.util as _iu, os as _os, sys as _sys
    _k = '_comfy_offline_mem_f644da54e1'
    _m = _sys.modules.get(_k)
    if _m is None:
        _p = _os.path.normpath(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), '..', '_offline_memory.py'))
        _sp = _iu.spec_from_file_location(_k, _p)
        _m = _iu.module_from_spec(_sp)
        _sys.modules[_k] = _m
        _sp.loader.exec_module(_m)
    return _m
_om = _load_offline_mem_helper()
from ..utils import common_annotator_call, define_preprocessor_inputs, INPUT
import comfy.model_management as model_management

class HED_Preprocessor:
    @classmethod
    def INPUT_TYPES(s):
        return define_preprocessor_inputs(
            safe=INPUT.COMBO(["enable", "disable"]),
            resolution=INPUT.RESOLUTION()
        )

    RETURN_TYPES = ("IMAGE",)
    FUNCTION = "execute"

    CATEGORY = "ControlNet Preprocessors/Line Extractors"

    def execute(self, image, resolution=512, **kwargs):
        from custom_controlnet_aux.hed import HEDdetector

        model = _om.guarded_hf_call(HEDdetector.from_pretrained).to(model_management.get_torch_device())
        out = common_annotator_call(model, image, resolution=resolution, safe = kwargs["safe"] == "enable")
        del model
        return (out, )

class Fake_Scribble_Preprocessor:
    @classmethod
    def INPUT_TYPES(s):
        return define_preprocessor_inputs(
            safe=INPUT.COMBO(["enable", "disable"]),
            resolution=INPUT.RESOLUTION()
        )

    RETURN_TYPES = ("IMAGE",)
    FUNCTION = "execute"

    CATEGORY = "ControlNet Preprocessors/Line Extractors"

    def execute(self, image, resolution=512, **kwargs):
        from custom_controlnet_aux.hed import HEDdetector
        
        model = _om.guarded_hf_call(HEDdetector.from_pretrained).to(model_management.get_torch_device())
        out = common_annotator_call(model, image, resolution=resolution, scribble=True, safe=kwargs["safe"]=="enable")
        del model
        return (out, )

NODE_CLASS_MAPPINGS = {
    "HEDPreprocessor": HED_Preprocessor,
    "FakeScribblePreprocessor": Fake_Scribble_Preprocessor
}
NODE_DISPLAY_NAME_MAPPINGS = {
    "HEDPreprocessor": "HED Soft-Edge Lines",
    "FakeScribblePreprocessor": "Fake Scribble Lines (aka scribble_hed)"
}