PYTHON := venv/bin/python
PIP := $(PYTHON) -m pip

.PHONY: venv install_requirements run test

venv: $(PYTHON)

$(PYTHON):
	python3 -m venv venv

install_requirements: venv
	$(PIP) install -r requirements.txt

run: venv
	$(PYTHON) server.py

test: venv
	$(PYTHON) -m pytest -v
