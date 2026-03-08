.PHONY: help install test test-cov lint format fix build clean update

help:
	@echo "Timsy Utils - Development Tasks"
	@echo ""
	@echo "Available commands:"
	@echo "  make install      - Install/sync all dependencies"
	@echo "  make test         - Run all tests"
	@echo "  make test-cov     - Run tests with coverage report"
	@echo "  make lint         - Check code with ruff"
	@echo "  make format       - Format code with ruff"
	@echo "  make fix          - Auto-fix linting issues"
	@echo "  make build        - Build the package"
	@echo "  make clean        - Remove build artifacts"
	@echo "  make update       - Update all dependencies"
	@echo ""

install:
	@echo "Installing dependencies..."
	uv sync

test:
	@echo "Running tests..."
	uv run pytest

test-cov:
	@echo "Running tests with coverage..."
	uv run pytest --cov=src/timsy_utils --cov-report=html --cov-report=term
	@echo "Coverage report generated in htmlcov/index.html"

lint:
	@echo "Checking code with ruff..."
	uv run ruff check .

format:
	@echo "Formatting code with ruff..."
	uv run ruff format .

fix:
	@echo "Auto-fixing linting issues..."
	uv run ruff check --fix .

build:
	@echo "Building package..."
	uv build
	@echo "Build artifacts created in dist/"

clean:
	@echo "Cleaning build artifacts..."
	rm -rf dist build *.egg-info htmlcov .coverage .pytest_cache
	find . -type d -name __pycache__ -exec rm -rf {} +
	@echo "Clean complete!"

update:
	@echo "Updating dependencies..."
	uv lock --upgrade
	uv sync
	@echo "Dependencies updated!"

