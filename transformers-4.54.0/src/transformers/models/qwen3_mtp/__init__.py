from typing import TYPE_CHECKING

from transformers.utils import (
    OptionalDependencyNotAvailable,
    _LazyModule,
    is_torch_available,
)

_import_structure = {
    "configuration_qwen3_mtp": ["Qwen3MTPConfig"],
    "modeling_qwen3_mtp": [
        "Qwen3ForCausalLMWithMTP",
        "Qwen3ModelWithMTP",
        "Qwen3MTPLayers",
    ],
}

try:
    if not is_torch_available():
        raise OptionalDependencyNotAvailable()
except OptionalDependencyNotAvailable:
    pass
else:
    pass

if TYPE_CHECKING:
    from .configuration_qwen3_mtp import Qwen3MTPConfig
    from .modeling_qwen3_mtp import (
        Qwen3ForCausalLMWithMTP,
        Qwen3ModelWithMTP,
        Qwen3MTPLayers,
    )
else:
    import sys

    _file = globals()["__file__"]
    sys.modules[__name__] = _LazyModule(__name__, _file, _import_structure, module_spec=__spec__)
