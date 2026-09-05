install:
	@pip install -q pygame-ce commentjson flake8 mypy
	@pip install -q mazegenerator-2.1.0-py3-none-any.whl


run: install
	@python3 pac-man.py config.json

debug:
	@python -m pac-man.py config.json

clean:
	@rm -rf __pycache__
	@rm -rf */__pycache__
	@rm -rf .mypy_cache

lint:
	@flake8 .
	@mypy . --warn-return-any --warn-unused-ignores --ignore-missing-imports --disallow-untyped-defs --check-untyped-defs

.PHONY: install run debug clean lint