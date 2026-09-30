.DEFAULT_GOAL:= run

PIP = ./venv/bin/pip
PYTHON = ./venv/bin/python3

venv: 
	@python -m venv venv

build:
	./build.sh

install: venv
	@$(PIP) install -q pygame-ce commentjson flake8 mypy pydantic
	@$(PIP) install -q mazegenerator-2.1.0-py3-none-any.whl


run: install
	@$(PYTHON) pac-man.py config.json

debug: install
	@$(PYTHON) -m pdb pac-man.py config.json

clean:
	@rm -rf __pycache__
	@rm -rf */__pycache__
	@rm -rf .mypy_cache
	@rm -rf ./venv
	@rm -rf dist build Pacman.spec

lint: install
	@$(PYTHON) -m flake8 . --exclude=venv
	@$(PYTHON) -m mypy . --warn-return-any --warn-unused-ignores --ignore-missing-imports --disallow-untyped-defs --check-untyped-defs

lint-strict: install
	@$(PYTHON) -m flake8 . --exclude=venv
	@$(PYTHON) -m mypy . --strict

.PHONY: venv install run debug clean lint lint-strict