install:
	uv sync

run:
	uv run python -m txt_merge.main

lint:
	uv run ruff check

lint-fix:
	uv run ruff check --fix