run:
	python3 app.py

test:
	python3 tests/test_smoke.py

lint:
	python3 -m py_compile app.py

.PHONY: run test lint
