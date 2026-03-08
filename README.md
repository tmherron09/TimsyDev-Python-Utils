# Timsy Utils

A collection of utility modules for TimsyDev projects, organized as a Python package. This library provides reusable components for configuration, logging, HTTP, CSV, SQL, and more.

📚 **Documentation:** [QUICKSTART.md](QUICKSTART.md) | [UV_GUIDE.md](UV_GUIDE.md) | [CONTRIBUTING.md](CONTRIBUTING.md)

## Features
- Modular utilities for common tasks
- Organized by functionality (config, logger, SQL, etc.)
- Designed for easy integration into your projects

## Installation

### Using UV (Recommended)

This project uses [UV](https://github.com/astral-sh/uv) for fast dependency management and packaging.

#### For Local Development

Clone this repository and sync dependencies:

```bash
# Install UV if you haven't already
pip install uv

# Clone and navigate to the project
git clone https://github.com/tmherron09/TimsyDev-Python-Utils.git
cd TimsyUtils

# Sync dependencies and install in editable mode
uv sync
```

#### As a Dependency

Add to your project using UV:

```bash
uv add git+https://github.com/tmherron09/TimsyDev-Python-Utils.git
```

Or add to your `pyproject.toml`:

```toml
dependencies = [
    "timsy-utils @ git+https://github.com/tmherron09/TimsyDev-Python-Utils.git"
]
```

### Using pip (Alternative)

You can also install using traditional pip:

```bash
pip install -e .
```

Or directly from GitHub:

```bash
pip install git+https://github.com/tmherron09/TimsyDev-Python-Utils.git
```

This allows you to edit the code in `src/timsy_utils` and have changes reflected immediately.

## Usage Example

Import and use modules in your Python code:

```python
from timsy_utils.timsy_config import config
from timsy_utils.timsy_logger import timsy_logger

config_data = config.load_config('config.ini')
logger = timsy_logger.get_logger()
logger.info("Timsy Utils is ready!")
```

## Project Structure

```
TimsyUtils/
├── pyproject.toml                # Project metadata and build configuration
├── README.md                     # Project documentation
└── src/
    └── timsy_utils/
        ├── timsy_appdata/
        │   ├── __init__.py
        │   └── timsy_appdata.py
        ├── timsy_config/
        │   ├── __init__.py
        │   └── config.py
        ├── timsy_csv/
        │   ├── __init__.py
        │   └── timsy_csv_misc.py
        ├── timsy_http/
        │   └── __init__.py
        ├── timsy_json/
        │   ├── __init__.py
        │   └── JsonService.py
        ├── timsy_logger/
        │   ├── __init__.py
        │   ├── _constants.py
        │   ├── handler_config.py
        │   ├── handler_factory.py
        │   ├── handler_type.py
        │   ├── logging_broadcaster.py
        │   ├── logging_misc.py
        │   └── timsy_logger.py
        ├── timsy_markdown_generator/
        │   ├── __init__.py
        │   └── dynamo_md_generator.py
        ├── timsy_misc/
        │   ├── __init__.py
        │   └── class_file_generator.py
        ├── timsy_mvc/
        │   ├── main.py
        │   ├── readme.md
        │   ├── step_by_step_tutorial.md
        │   ├── controllers/
        │   │   ├── home.py
        │   │   └── main.py
        │   ├── models/
        │   │   ├── home.py
        │   │   └── main.py
        │   ├── timsy_mvc_template/
        │   │   ├── controller.py
        │   │   ├── main.py
        │   │   ├── model.py
        │   │   └── view.py
        │   └── views/
        │       ├── home.py
        │       ├── main.py
        │       └── root.py
        ├── timsy_service_locator/
        │   ├── __init__.py
        │   ├── _constants.py
        │   └── service_locator.py
        ├── timsy_services/
        │   ├── __init__.py
        │   ├── _constants.py
        │   ├── ConfigService.py
        │   ├── HttpService.py
        │   └── ServiceLocator.py
        ├── timsy_sql/
        │   ├── __init__.py
        │   ├── query_model.py
        │   ├── sql_builder.py
        │   ├── sql_conn.py
        │   ├── sql_file.py
        │   ├── SqlServerConnection.py
        │   ├── timsy_alchemy.py
        │   ├── timsy_sql_util.py
        │   ├── misc_scripts/
        │   │   ├── build_string_agg.sql
        │   │   ├── example_basic_query.sql
        │   │   ├── example_query_format_params.sql
        │   │   ├── example_query_with_params.sql
        │   │   └── show_play.sql
        │   └── sql_models/
        │       ├── __init__.py
        │       ├── column_entry.py
        │       ├── column_instance.py
        │       ├── database_model.py
        │       ├── join_table.py
        │       ├── join_types.py
        │       ├── note_model.py
        │       ├── on_clause.py
        │       ├── proc.py
        │       ├── server_model.py
        │       ├── sql_column_type.py
        │       ├── sql_model_helpers.py
        │       ├── table_info.py
        │       └── table_relationship.py
        ├── timsy_tcl/
        │   ├── __init__.py
        │   ├── main.py
        │   ├── root_tk_call_proc_guide.md
        │   ├── style_01.tcl
        │   ├── tcl_file_guide.md
        │   ├── tcl_label_reference.md
        │   └── theme_01.tcl
        └── timsy_tk/
            ├── __init__.py
            ├── tk_constant_enums.py
            ├── assets/
            │   ├── __init__.py
            │   └── python_logo.ico
            ├── components/
            │   ├── __init__.py
            │   ├── app_frame.py
            │   ├── image_attribution
            │   └── image_button - Copy.png
            └── unorganized/
```

## Development

This project uses UV for dependency management and development workflows.

### Common Development Commands

```bash
# Sync dependencies (install/update based on uv.lock)
uv sync

# Add a new dependency
uv add package-name

# Add a development dependency
uv add --dev package-name

# Run tests with pytest
uv run pytest

# Run linting with ruff
uv run ruff check .

# Format code with ruff
uv run ruff format .

# Build the package
uv build

# Run a Python script in the project environment
uv run python your_script.py

# Open a Python REPL with the project environment
uv run python
```

### Running Tests

```bash
# Run all tests
uv run pytest

# Run with coverage
uv run pytest --cov=src/timsy_utils --cov-report=html
```

### Building and Publishing

```bash
# Build wheel and source distribution
uv build

# The built packages will be in the dist/ directory
```

### Convenience Scripts

For common tasks, you can use the provided task runner scripts:

**Windows (PowerShell):**
```powershell
.\tasks.ps1 install    # Install dependencies
.\tasks.ps1 test       # Run tests
.\tasks.ps1 test-cov   # Run tests with coverage
.\tasks.ps1 lint       # Check code style
.\tasks.ps1 format     # Format code
.\tasks.ps1 build      # Build package
.\tasks.ps1 clean      # Clean build artifacts
.\tasks.ps1 help       # Show all commands
```

**Unix/Linux/macOS (Make):**
```bash
make install    # Install dependencies
make test       # Run tests
make test-cov   # Run tests with coverage
make lint       # Check code style
make format     # Format code
make build      # Build package
make clean      # Clean build artifacts
make help       # Show all commands
```

For more detailed information about using UV with this project, see [UV_GUIDE.md](UV_GUIDE.md).

## Configuration

Some modules (like `timsy_config`) expect a `config.ini` file. Place your `config.ini` in the project root or specify its path when loading configuration.

## Contributing

Contributions are welcome! Please open issues or submit pull requests.

## License

MIT License
