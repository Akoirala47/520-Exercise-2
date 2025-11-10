import importlib.util
import os
from pathlib import Path
from typing import Any, Callable


ROOT = Path(__file__).resolve().parents[1]
DEFAULT_SRC_DIR = ROOT / "src"


def _get_src_dir() -> Path:
    override = os.environ.get("SRC_DIR")
    if override:
        p = ROOT / override
        return p
    return DEFAULT_SRC_DIR


def load_function(problem_id: str, function_name: str) -> Callable[..., Any]:
    """
    Dynamically load function from module file under SRC_DIR.
    """
    src_dir = _get_src_dir()
    module_path = src_dir / f"{problem_id}.py"
    if not module_path.exists():
        raise ImportError(f"Module not found for problem '{problem_id}' at {module_path}")
    spec = importlib.util.spec_from_file_location(f"exercise2.{problem_id}", module_path)
    if spec is None or spec.loader is None:
        raise ImportError(f"Failed to create spec for {module_path}")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)  # type: ignore[arg-type]
    try:
        func = getattr(mod, function_name)
    except AttributeError as e:
        raise AttributeError(f"Function '{function_name}' not found in module '{module_path.name}'") from e
    return func


