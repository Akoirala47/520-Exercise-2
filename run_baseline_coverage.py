import json
import os
import subprocess
import sys
from pathlib import Path
from typing import Dict, Any, List, Tuple, Optional
import xml.etree.ElementTree as ET
import csv


ROOT = Path(__file__).resolve().parent
PROBLEMS_JSON = ROOT / "data" / "problems.json"
TESTS_DIR = ROOT / "tests"
SRC_DIR = ROOT / "src"
COVERAGE_DIR = ROOT / "coverage_reports"
REPORTS_DIR = ROOT / "reports"


def _compute_file_coverage(xml_path: Path, target_rel_path: str) -> Tuple[float, float]:
    """
    Compute line and branch coverage for a specific file (relative path like 'src/foo.py')
    from a coverage.py XML report.
    """
    if not xml_path.exists():
        return 0.0, 0.0
    tree = ET.parse(str(xml_path))
    root = tree.getroot()
    # coverage.py XML is Cobertura-like: classes/class@filename with lines/line
    class_elems = root.findall(".//class")
    # Try exact match on filename, else fallback to endswith
    target_elem: Optional[ET.Element] = None
    target_basename = Path(target_rel_path).name
    for cls in class_elems:
        fname = cls.attrib.get("filename", "")
        if fname == target_rel_path:
            target_elem = cls
            break
    if target_elem is None:
        for cls in class_elems:
            fname = cls.attrib.get("filename", "")
            if fname.endswith(target_rel_path):
                target_elem = cls
                break
    if target_elem is None:
        # Some coverage XMLs store only the basename, e.g., "is_palindrome.py"
        for cls in class_elems:
            fname = cls.attrib.get("filename", "")
            if fname == target_basename or fname.endswith("/" + target_basename):
                target_elem = cls
                break
    if target_elem is None:
        return 0.0, 0.0
    # Line coverage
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
        # Branch coverage details
        if ln.attrib.get("branch", "false") == "true":
            cond = ln.attrib.get("condition-coverage", "")
            # Format like "50% (1/2)"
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


def run_pytest_for_problem(problem_id: str) -> Tuple[int, float, float]:
    """
    Run pytest for a single problem test file with coverage limited to its src file.
    Returns: (tests_passed, line_coverage_pct, branch_coverage_pct)
    """
    problem_cov_dir = COVERAGE_DIR / problem_id
    problem_cov_dir.mkdir(parents=True, exist_ok=True)
    test_file = TESTS_DIR / f"test_{problem_id}.py"
    src_file = SRC_DIR / f"{problem_id}.py"
    xml_out = problem_cov_dir / "coverage.xml"
    html_out = problem_cov_dir / "html"
    cmd = [
        sys.executable,
        "-m",
        "pytest",
        "-q",
        str(test_file),
        "--maxfail=0",
        "--disable-warnings",
        "--cov",
        str(SRC_DIR),
        "--cov-branch",
        "--cov-report",
        f"xml:{xml_out}",
        "--cov-report",
        f"html:{html_out}",
    ]
    env = dict(os.environ)  # copy
    env["SRC_DIR"] = "src"
    try:
        out = subprocess.check_output(cmd, cwd=str(ROOT), stderr=subprocess.STDOUT, env=env, text=True)
        output = out.strip().splitlines()
    except subprocess.CalledProcessError as e:
        output = e.output.strip().splitlines()
    # Parse "X passed" from pytest output
    passed = 0
    for line in output:
        if " passed" in line:
            # Handles both "== 4 passed in 0.03s ==" and "4 passed in 0.03s"
            try:
                parts = line.split()
                idx = parts.index("passed")
                passed = int(parts[idx - 1])
            except Exception:
                pass
    # Parse coverage.xml for this specific file
    rel_path = str((SRC_DIR / f"{problem_id}.py").relative_to(ROOT))
    line_cov, branch_cov = _compute_file_coverage(xml_out, rel_path)
    return passed, round(line_cov, 2), round(branch_cov, 2)


def main() -> None:
    REPORTS_DIR.mkdir(parents=True, exist_ok=True)
    COVERAGE_DIR.mkdir(parents=True, exist_ok=True)
    problems: List[Dict[str, Any]] = json.loads(PROBLEMS_JSON.read_text())
    rows: List[Dict[str, Any]] = []
    for p in problems:
        pid = p["id"]
        passed, line_cov, branch_cov = run_pytest_for_problem(pid)
        note = ""
        if branch_cov == 0.0 and line_cov > 0.0:
            note = "Branch coverage not reported; tool fallback to line coverage."
        rows.append(
            {
                "problem": pid,
                "tests_passed": passed,
                "line_coverage_pct": line_cov,
                "branch_coverage_pct": branch_cov,
                "notes": note,
            }
        )
        print(f"{pid}: {passed} passed | line {line_cov}% | branch {branch_cov}%")
    # Write CSV summary
    out_csv = REPORTS_DIR / "baseline_coverage.csv"
    with out_csv.open("w", newline="") as f:
        writer = csv.DictWriter(
            f, fieldnames=["problem", "tests_passed", "line_coverage_pct", "branch_coverage_pct", "notes"]
        )
        writer.writeheader()
        writer.writerows(rows)
    print(f"Wrote baseline coverage summary -> {out_csv}")


if __name__ == "__main__":
    import os
    main()


