install:
	uv sync

run:
	uv run python -m txt_merge.main

lint:
	uv run ruff check

lint-fix:
	uv run ruff check --fix

test:
	pytest -v

.PHONY: install run lint lint-fix test