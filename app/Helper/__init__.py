import builtins
import inspect
from . import common


for name, obj in inspect.getmembers(common):
    if inspect.isfunction(obj) and name.startswith("flaskel_"):
        setattr(builtins, name, obj)
