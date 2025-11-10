PYTHON ?= python3

.PHONY: install baseline part2 faults clean

install:
	$(PYTHON) -m pip install -r requirements.txt

baseline:
	$(PYTHON) run_baseline_coverage.py

part2:
	$(PYTHON) run_part2_coverage.py

faults:
	$(PYTHON) run_fault_check.py
report:
	$(PYTHON) scripts/generate_submission.py

clean:
	rm -rf coverage_reports .pytest_cache .coverage *.xml */*.xml */html */*/html reports/*.csv reports/*.json


