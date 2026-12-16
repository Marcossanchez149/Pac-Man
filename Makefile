PYTHON		= python3
PIP			= $(PYTHON) -m pip

MAIN		= pacman.py
CONFIG		= config.json

MLX_WHL		= mlx-2.2-py3-none-any.whl
MAZE_WHL	= mazegenerator-2.1.0-py3-none-any.whl

MYPY_FLAGS	= --warn-return-any --warn-unused-ignores \
			  --ignore-missing-imports --disallow-untyped-defs \
			  --check-untyped-defs

.PHONY: all install run debug clean lint lint-strict

all: install

install:
	$(PIP) install $(MLX_WHL) $(MAZE_WHL) flake8 mypy

run:
	$(PYTHON) $(MAIN) $(CONFIG)

debug:
	$(PYTHON) -m pdb $(MAIN) $(CONFIG)

clean:
	find . -type d -name "__pycache__" -exec rm -rf {} +
	find . -type d -name ".mypy_cache" -exec rm -rf {} +
	find . -type d -name ".pytest_cache" -exec rm -rf {} +
	find . -type f -name "*.pyc" -delete

lint:
	$(PYTHON) -m flake8 .
	$(PYTHON) -m mypy . $(MYPY_FLAGS)

lint-strict:
	$(PYTHON) -m flake8 .
	$(PYTHON) -m mypy . --strict