import json
from pathlib import Path
from typing import Dict, Any, List


ROOT = Path(__file__).resolve().parents[1]
PROBLEMS_JSON = ROOT / "data" / "problems.json"
TESTS_DIR = ROOT / "tests"


HEADER_SIMPLE = "from .conftest import load_function\n\n"
HEADER_WITH_PYTEST = "import pytest\nfrom .conftest import load_function\n\n"


def to_test_module(problem: Dict[str, Any]) -> str:
    pid = problem["id"]
    fname = problem["function_name"]
    tests: List[str] = problem["tests"]
    needs_pytest = any("pytest" in t for t in tests)
    header = HEADER_WITH_PYTEST if needs_pytest else HEADER_SIMPLE

    body_lines = [
        f"def test_{pid}_cases():",
        f"    func = load_function({pid!r}, {fname!r})",
    ]
    for t in tests:
        if "pytest.raises" in t:
            # Convert "import pytest; pytest.raises(...)" to context manager
            # Example: "import pytest; pytest.raises(ValueError, factorial, -1)"
            # becomes:
            # with pytest.raises(ValueError):
            #     func(-1)
            try:
                inside = t.split("pytest.raises(", 1)[1].rsplit(")", 1)[0]
                exc, rest = inside.split(",", 1)
                rest = rest.strip()
                if rest.startswith(fname):
                    rest_call = rest[len(fname):].strip()
                    if rest_call.startswith(","):
                        rest_call = rest_call[1:].strip()
                    call = f"func({rest_call})"
                else:
                    # Fallback: treat everything after exception as argument list to func
                    call = f"func({rest})"
                body_lines.append(f"    with pytest.raises({exc.strip()}):")
                body_lines.append(f"        {call}")
            except Exception:
                # Fallback: keep raw assert style if parsing fails
                body_lines.append(f"    {t}")
        else:
            # Convert "assert func(args) == expected" to use 'func'
            if t.strip().startswith("assert " + fname):
                call_part = t.strip()[len("assert " + fname):].lstrip()
                body_lines.append(f"    assert func{call_part}")
            else:
                # If the test already uses the target name (e.g., reverse_string(...))
                if t.strip().startswith("assert " + pid):
                    replaced = t.replace(pid + "(", "func(")
                    body_lines.append(f"    {replaced}")
                else:
                    body_lines.append(f"    {t}")

    return header + "\n".join(body_lines) + "\n"


def main() -> None:
    TESTS_DIR.mkdir(parents=True, exist_ok=True)
    problems = json.loads(PROBLEMS_JSON.read_text())
    for p in problems:
        pid = p["id"]
        out = to_test_module(p)
        (TESTS_DIR / f"test_{pid}.py").write_text(out)
    print(f"Wrote tests to {TESTS_DIR}")


if __name__ == "__main__":
    main()


