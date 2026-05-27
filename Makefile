NAME		= a_maze_ing.py
CONFIG		= config.txt
REQUIREMENTS	= requirements.txt
MYPY_FLAGS	= --warn-return-any --warn-unused-ignores --ignore-missing-imports \
			  --disallow-untyped-defs --check-untyped-defs
VENV_NAME	= venv
PYTHON		= $(VENV_NAME)/bin/python
PIP		= $(VENV_NAME)/bin/pip

venv_create:
	test -d $(VENV_NAME) || python3 -m venv $(VENV_NAME)

install: venv_create
	$(PIP) install -r $(REQUIREMENTS)

build:
	$(PYTHON) -m build --outdir .

run:
	$(PYTHON) $(NAME) $(CONFIG)

debug:
	$(PYTHON) -m pdb $(NAME) $(CONFIG)

clean:
	find . -type d -name "__pycache__" -exec rm -rf {} +
	find . -type d -name ".mypy_cache" -exec rm -rf {} +
	rm -rf build/ mazegen.egg-info/ mazegen-*.whl mazegen-*.tar.gz

fclean: clean
	rm -rf $(VENV_NAME)/

re: fclean build

lint:
	-$(PYTHON) -m flake8 . --exclude $(VENV_NAME)
	-$(PYTHON) -m mypy . $(MYPY_FLAGS) --exclude $(VENV_NAME)

lint-strict:
	-$(PYTHON) -m flake8 . --exclude $(VENV_NAME)
	-$(PYTHON) -m mypy . --strict --exclude $(VENV_NAME)

.PHONY: venv_create install build run debug clean fclean re lint lint-strict
