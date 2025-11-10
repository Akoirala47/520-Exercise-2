import subprocess
import sys
from pathlib import Path
from typing import Tuple, List, Dict, Any, Optional
import xml.etree.ElementTree as ET
import csv
import os


ROOT = Path(__file__).resolve().parent
TESTS_DIR = ROOT / "tests"
TESTS_IMPROVED_DIR = ROOT / "tests_improved"
SRC_DIR = ROOT / "src"
COVERAGE_DIR = ROOT / "coverage_reports"
REPORTS_DIR = ROOT / "reports"

SELECTED = ["is_palindrome", "two_sum"]


def _parse_pytest_passed(output_lines: List[str]) -> int:
    passed = 0
    for line in output_lines:
        if " passed" in line:
            try:
                parts = line.split()
                idx = parts.index("passed")
                passed = int(parts[idx - 1])
            except Exception:
                pass
    return passed


def _parse_coverage(xml_path: Path) -> Tuple[float, float]:
    # Unused after we moved to per-file coverage calculation; keep for fallback.
    line_cov = 0.0
    branch_cov = 0.0
    if not xml_path.exists():
        return 0.0, 0.0
    try:
        tree = ET.parse(str(xml_path))
        root = tree.getroot()
        line_cov = float(root.attrib.get("line-rate", "0")) * 100.0
        branch_cov = float(root.attrib.get("branch-rate", "0")) * 100.0
    except Exception:
        pass
    return round(line_cov, 2), round(branch_cov, 2)


def _compute_file_coverage(xml_path: Path, target_rel_path: str) -> Tuple[float, float]:
    if not xml_path.exists():
        return 0.0, 0.0
    tree = ET.parse(str(xml_path))
    root = tree.getroot()
    class_elems = root.findall(".//class")
    target_elem: Optional[ET.Element] = None
    target_basename = Path(target_rel_path).name
    for cls in class_elems:
        fname = cls.attrib.get("filename", "")
        if fname == target_rel_path or fname.endswith(target_rel_path):
            target_elem = cls
            break
    if target_elem is None:
        # Fallback to basename match
        for cls in class_elems:
            fname = cls.attrib.get("filename", "")
            if fname == target_basename or fname.endswith("/" + target_basename):
                target_elem = cls
                break
    if target_elem is None:
        return 0.0, 0.0
    lines = target_elem.findall(".//line")
    total_lines = 0
    covered_lines = 0
    total_branches = 0
    covered_branches = 0
    for ln in lines:
        total_lines += 1
        hits = int(ln.attrib.get("hits", "0"))
        if hits > 0:
            covered_lines += 1
        if ln.attrib.get("branch", "false") == "true":
            cond = ln.attrib.get("condition-coverage", "")
            if "(" in cond and "/" in cond:
                try:
                    inside = cond.split("(", 1)[1].split(")", 1)[0]
                    covered, total = inside.split("/", 1)
                    covered_branches += int(covered.strip())
                    total_branches += int(total.strip())
                except Exception:
                    pass
    line_cov = (covered_lines / total_lines * 100.0) if total_lines > 0 else 0.0
    branch_cov = (covered_branches / total_branches * 100.0) if total_branches > 0 else 0.0
    return round(line_cov, 2), round(branch_cov, 2)


def _run_pytest(args: List[str], env: Dict[str, str]) -> List[str]:
    try:
        out = subprocess.check_output(args, cwd=str(ROOT), stderr=subprocess.STDOUT, env=env, text=True)
        return out.strip().splitlines()
    except subprocess.CalledProcessError as e:
        return e.output.strip().splitlines()


def run_compare(problem_id: str) -> Dict[str, Any]:
    src_file = SRC_DIR / f"{problem_id}.py"
    env = dict(os.environ)
    env["SRC_DIR"] = "src"

    # Baseline
    cov_dir_before = COVERAGE_DIR / f"{problem_id}_before"
    cov_dir_before.mkdir(parents=True, exist_ok=True)
    xml_before = cov_dir_before / "coverage.xml"
    html_before = cov_dir_before / "html"
    args_before = [
        sys.executable,
        "-m",
        "pytest",
        "-q",
        str(TESTS_DIR / f"test_{problem_id}.py"),
        "--maxfail=0",
        "--disable-warnings",
        "--cov",
        str(SRC_DIR),
        "--cov-branch",
        "--cov-report",
        f"xml:{xml_before}",
        "--cov-report",
        f"html:{html_before}",
    ]
    out_before = _run_pytest(args_before, env)
    passed_before = _parse_pytest_passed(out_before)
    rel = str((SRC_DIR / f"{problem_id}.py").relative_to(ROOT))
    line_before, branch_before = _compute_file_coverage(xml_before, rel)

    # After (baseline + improved)
    cov_dir_after = COVERAGE_DIR / f"{problem_id}_after"
    cov_dir_after.mkdir(parents=True, exist_ok=True)
    xml_after = cov_dir_after / "coverage.xml"
    html_after = cov_dir_after / "html"
    args_after = [
        sys.executable,
        "-m",
        "pytest",
        "-q",
        str(TESTS_DIR / f"test_{problem_id}.py"),
        str(TESTS_IMPROVED_DIR / f"test_{problem_id}_improved.py"),
        "--maxfail=0",
        "--disable-warnings",
        "--cov",
        str(SRC_DIR),
        "--cov-branch",
        "--cov-report",
        f"xml:{xml_after}",
        "--cov-report",
        f"html:{html_after}",
    ]
    out_after = _run_pytest(args_after, env)
    passed_after = _parse_pytest_passed(out_after)
    line_after, branch_after = _compute_file_coverage(xml_after, rel)

    return {
        "problem": problem_id,
        "tests_passed_before": passed_before,
        "line_cov_before": line_before,
        "branch_cov_before": branch_before,
        "tests_passed_after": passed_after,
        "line_cov_after": line_after,
        "branch_cov_after": branch_after,
    }


def main() -> None:
    REPORTS_DIR.mkdir(parents=True, exist_ok=True)
    COVERAGE_DIR.mkdir(parents=True, exist_ok=True)
    rows: List[Dict[str, Any]] = []
    for pid in SELECTED:
        res = run_compare(pid)
        rows.append(res)
        print(
            f"{pid} | before: {res['tests_passed_before']} passed, "
            f"line {res['line_cov_before']}% / branch {res['branch_cov_before']}% | "
            f"after: {res['tests_passed_after']} passed, "
            f"line {res['line_cov_after']}% / branch {res['branch_cov_after']}%"
        )
    out_csv = REPORTS_DIR / "part2_summary.csv"
    with out_csv.open("w", newline="") as f:
        writer = csv.DictWriter(
            f,
            fieldnames=[
                "problem",
                "tests_passed_before",
                "line_cov_before",
                "branch_cov_before",
                "tests_passed_after",
                "line_cov_after",
                "branch_cov_after",
            ],
        )
        writer.writeheader()
        writer.writerows(rows)
    print(f"Wrote Part 2 summary -> {out_csv}")


if __name__ == "__main__":
    main()


