import torch
from torch.optim import Optimizer
from lightning.pytorch import LightningModule
from lightning.pytorch.callbacks import BasePredictionWriter

def get_system(**kwargs) -> LightningModule:
    MAP = {
        'ar': ('.ar', 'ARSystem'),
        'skin': ('.skin', 'SkinSystem'),
    }
    __target__ = kwargs['__target__']
    assert __target__ in MAP, f"expect: [{','.join(MAP.keys())}], found: {__target__}"
    del kwargs['__target__']
    import importlib
    module_name, class_name = MAP[__target__]
    module = importlib.import_module(module_name, package=__package__)
    return getattr(module, class_name)(**kwargs)

def get_writer(**kwargs) -> BasePredictionWriter:
    MAP = {
        'ar': ('.ar', 'ARWriter'),
        'skin': ('.skin', 'SkinWriter'),
    }
    __target__ = kwargs['__target__']
    assert __target__ in MAP, f"expect: [{','.join(MAP.keys())}], found: {__target__}"
    del kwargs['__target__']
    import importlib
    module_name, class_name = MAP[__target__]
    module = importlib.import_module(module_name, package=__package__)
    return getattr(module, class_name)(**kwargs)
