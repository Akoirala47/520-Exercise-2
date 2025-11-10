import json
import os
import subprocess
import sys
from pathlib import Path
from typing import Dict, List, Any


ROOT = Path(__file__).resolve().parent
TESTS_DIR = ROOT / "tests"
TESTS_IMPROVED_DIR = ROOT / "tests_improved"
REPORTS_DIR = ROOT / "reports"

SELECTED = ["is_palindrome", "two_sum"]


def run_fault_for_problem(pid: str) -> Dict[str, Any]:
    env = dict(os.environ)
    env["SRC_DIR"] = "src_buggy"  # point tests at buggy implementations
    args = [
        sys.executable,
        "-m",
        "pytest",
        str(TESTS_DIR / f"test_{pid}.py"),
        str(TESTS_IMPROVED_DIR / f"test_{pid}_improved.py"),
        "--maxfail=9999",
        "--disable-warnings",
    ]
    try:
        out = subprocess.check_output(args, cwd=str(ROOT), stderr=subprocess.STDOUT, env=env, text=True)
        lines = out.strip().splitlines()
        rc = 0
    except subprocess.CalledProcessError as e:
        lines = e.output.strip().splitlines()
        rc = e.returncode
    failed_tests: List[str] = []
    for line in lines:
        line = line.strip()
        if line.startswith("FAILED ") and ("::" in line):
            # Example: FAILED tests_improved/test_is_palindrome_improved.py::test_is_palindrome_unicode_and_punct
            failed_tests.append(line.replace("FAILED ", "", 1))
    return {
        "problem": pid,
        "return_code": rc,
        "failed": rc != 0,
        "failed_tests": failed_tests,
    }


def main() -> None:
    REPORTS_DIR.mkdir(parents=True, exist_ok=True)
    results: List[Dict[str, Any]] = []
    for pid in SELECTED:
        res = run_fault_for_problem(pid)
        results.append(res)
        if res["failed"]:
            print(f"{pid}: tests FAILED as expected. Failed tests:")
            for t in res["failed_tests"]:
                print(f"  - {t}")
        else:
            print(f"{pid}: tests PASSED unexpectedly (no failure detected).")
    out_json = REPORTS_DIR / "fault_detection.json"
    out_json.write_text(json.dumps(results, indent=2))
    print(f"Wrote fault detection results -> {out_json}")


if __name__ == "__main__":
    main()


