# AssertFlow — common test commands
# Usage: make <target>

PYTEST = .venv/bin/pytest

# ── Test Data (run once per environment) ──────────────────────────────────────
test-data:
	$(PYTEST) tests/test_data/

# ── Re-runnable suites ────────────────────────────────────────────────────────
basic-flow:
	$(PYTEST) tests/basic_flow/

e2e:
	$(PYTEST) tests/e2e/

# ── Full suite (test_data → basic_flow → e2e) ─────────────────────────────────
all:
	$(PYTEST)

# ── Targeted run (usage: make file=tests/basic_flow/01_locations.py one) ──────
one:
	$(PYTEST) $(file)
