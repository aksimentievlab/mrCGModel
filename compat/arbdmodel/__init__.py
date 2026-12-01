"""Deprecated alias of :mod:`mrcgmodel`. Use ``import mrcgmodel``."""
import importlib
import importlib.abc
import importlib.util
import sys
import warnings

_OLD, _NEW = __name__, "mrcgmodel"
warnings.warn(f"'{_OLD}' is renamed to '{_NEW}'; update your imports.",
              DeprecationWarning, stacklevel=2)


class _AliasLoader(importlib.abc.Loader):
    def create_module(self, spec):
        self._mod = importlib.import_module(_NEW + spec.name[len(_OLD):])
        self._spec = self._mod.__spec__
        return self._mod

    def exec_module(self, module):
        module.__spec__ = self._spec


class _AliasFinder(importlib.abc.MetaPathFinder):
    def find_spec(self, fullname, path, target=None):
        if fullname.startswith(_OLD + "."):
            return importlib.util.spec_from_loader(fullname, _AliasLoader())
        return None


if not any(isinstance(f, _AliasFinder) for f in sys.meta_path):
    sys.meta_path.insert(0, _AliasFinder())

_new = importlib.import_module(_NEW)
__path__ = []
__all__ = list(getattr(_new, "__all__", []))


def __getattr__(name):
    return getattr(_new, name)


def __dir__():
    return dir(_new)
