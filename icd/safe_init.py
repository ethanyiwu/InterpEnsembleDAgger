"""Load downloaded LIBERO(-PRO) init-state files without running arbitrary pickle code.

The files are torch zip archives whose data.pkl only rebuilds numpy arrays. This
unpickler allows exactly those numpy globals and refuses everything else, so a
tampered file cannot execute code.
"""
import pickle
import zipfile

import numpy as np

_ALLOWED = {
    ("numpy.core.multiarray", "_reconstruct"), ("numpy._core.multiarray", "_reconstruct"),
    ("numpy", "ndarray"), ("numpy", "dtype"),
}


class _NumpyOnly(pickle.Unpickler):
    def find_class(self, module, name):
        if (module, name) in _ALLOWED:
            mod = np.core.multiarray if name == "_reconstruct" else np
            return getattr(mod, name)
        raise pickle.UnpicklingError(f"refused global {module}.{name}")


def load_init_states(path):
    with zipfile.ZipFile(path) as z:
        name = next(n for n in z.namelist() if n.endswith("data.pkl"))
        with z.open(name) as f:
            return np.asarray(_NumpyOnly(f).load())
