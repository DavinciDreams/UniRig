from .spec import ModelSpec

def get_model(**kwargs) -> ModelSpec:
    MAP = {
        'unirig_ar': ('.unirig_ar', 'UniRigAR'),
        'unirig_skin': ('.unirig_skin', 'UniRigSkin'),
    }
    __target__ = kwargs['__target__']
    del kwargs['__target__']
    assert __target__ in MAP, f"expect: [{','.join(MAP.keys())}], found: {__target__}"
    import importlib
    module_name, class_name = MAP[__target__]
    module = importlib.import_module(module_name, package=__package__)
    return getattr(module, class_name)(**kwargs)
