# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [1.2.0] - 2026-03-08

### Added
- UV support for fast dependency management and packaging
- `uv.lock` file for reproducible builds
- `UV_GUIDE.md` with comprehensive UV usage documentation
- `CONTRIBUTING.md` with development guidelines and workflow
- `QUICKSTART.md` for quick migration reference
- `tasks.ps1` PowerShell task runner for Windows
- `Makefile` task runner for Unix/Linux/macOS
- GitHub Actions CI/CD workflow with UV support
- Basic test structure in `tests/` directory
- Sample tests to verify setup
- Tool configurations for pytest, ruff, and coverage
- VERSION file for version tracking

### Changed
- **BREAKING**: Migrated from setuptools to hatchling build backend
- Updated `pyproject.toml` with UV configuration and tool settings
- Updated `README.md` with UV installation and usage instructions
- Updated `.gitignore` with UV-specific entries
- Updated `requirements.txt` with note about UV being preferred
- Relaxed dependency version constraints (using `>=` instead of `==`)

### Development
- Added ruff for linting and formatting (replaces black, flake8, isort)
- Added pytest and pytest-cov as dev dependencies
- Configured code coverage reporting
- Added convenience scripts for common development tasks

### Infrastructure
- Added CI/CD pipeline testing on Ubuntu, Windows, and macOS
- Added Python 3.11, 3.12, and 3.13 support in CI
- Added coverage reporting integration

## [1.1.0] - Previous releases

Previous versions used setuptools and pip-based dependency management.
See git history for details.

---

## Migration Notes

### For Developers

If you're upgrading from an older version:

1. Install UV: `pip install uv`
2. Remove old virtual environment: `Remove-Item -Recurse -Force venv` (or `.venv`)
3. Sync dependencies: `uv sync`
4. Run tests to verify: `.\tasks.ps1 test`

### For Users

If you're using this package as a dependency:

#### Using UV (recommended):
```bash
uv add git+https://github.com/tmherron09/TimsyDev-Python-Utils.git
```

#### Using pip (still supported):
```bash
pip install git+https://github.com/tmherron09/TimsyDev-Python-Utils.git
```

The package remains fully compatible with pip-based workflows.

