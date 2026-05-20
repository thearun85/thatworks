make .PHONY: help install sync lint format typecheck test check clean build run

# Default target - runs when you type just `make`
help:
	@echo "Available targets:"
	@echo "  install	Install dependencies (including dev)"
	@echo "  sync		Sync dependencies to match lockfile"
	@echo "  lint		Run ruff lint checks"
	@echo "  format		Run ruff format (modifies files)"
	@echo "  typecheck	Run mypy"
	@echo "  test		Run pytest"
	@echo "  check		Run lint + typecheck + test (CI pipeline)"
	@echo "  clean		Remove caches and build artefacts"
	@echo "  build		Build distributable package"
	@echo "  runs		Run the CLI (pass args with ARGS=...)"

install:
	uv sync --all-extras

sync:
	uv sync --all-extras --frozen

lint:
	uv run ruff check src tests

format:
	uv run ruff format src tests
	uv run ruff check --fix src tests

typecheck:
	uv run mypy

test:
	uv run pytest

check: lint typecheck test

clean:
	rm -rf .pytest_cache .ruff_cache .mypy_cache
	rm -rf dist build *.egg-info
	rm -rf .coverage htmlcov
	find . -type d -name __pycache__ -exec rm -rf {} +

build:
	uv build

run:
	uv run works $(ARGS)


