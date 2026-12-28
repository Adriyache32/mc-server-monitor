import importlib.util
import sys
import types
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]


def _stub_tkinter():
    """Permite importar la GUI en entornos sin Tk (CI headless)."""
    try:
        import tkinter  # noqa: F401
        return
    except ImportError:
        pass
    tk = types.ModuleType("tkinter")
    tk.Frame = object
    for name in ("ttk", "messagebox", "simpledialog"):
        sub = types.ModuleType(f"tkinter.{name}")
        setattr(tk, name, sub)
        sys.modules[f"tkinter.{name}"] = sub
    sys.modules["tkinter"] = tk


@pytest.fixture(scope="session")
def mcctl():
    _stub_tkinter()
    spec = importlib.util.spec_from_file_location("mcctl_gui", ROOT / "gui" / "mcctl-gui.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod
