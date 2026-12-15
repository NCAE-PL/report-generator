# Zefir Report Generator Documentation

Zefir Report Generator is a Python library for generating analytical reports based on energy data. It automates the process of creating HTML reports using customizable templates and visualization components.

## Features
- Modular component-based architecture
- Support for custom report templates
- CLI for easy report generation
- Integration with Pandas, Jinja2, and Matplotlib

## Installation

Install the library locally:

```
pip install .
```

To install with test dependencies (for running tests):

```
pip install .[test]
```

Or, for development:

```
pip install -e .
```

## Project Structure

- `report_generator/` – main library module
  - `components/` – data processing and visualization components
  - `templates/` – HTML report templates and related files
  - `cli.py` – command-line interface for report generation
  - `engine.py` – report generation engine
  - `core.py`, `base_component.py`, `component_interface.py` – base classes and interfaces

## Quick Start

To generate a report, run:

```
generate_report --template <template_name> --input <input_data_path> --output <output_path>
```

Example:

```
generate_report --template 5_cities_analysis --input data/input.xlsx --output report/output.html
```

## Creating Custom Components

Extend the library by creating your own components in the `components/` directory. Each component should inherit from `BaseComponent` and implement the required methods.

## Creating Custom Templates

See [docs/TEMPLATES.md](TEMPLATES.md) for a complete guide to creating and using custom report templates, including:
- Template structure
- Python logic files
- Using partials and includes
- Rendering logic and entry point usage

## Report Templates

Templates are located in the `templates/` directory. Each template consists of HTML files and optionally an `index.py` file with report generation logic.

## Running Tests

To run all tests, use:

```
pytest
```

or, to run tests from a specific module or directory:

```
pytest test/components/html_components/base_components/
```

Pytest will automatically discover all tests in the test/ directory according to the structure matching the main application.

Test configuration is included in `pyproject.toml`.

## Requirements
- Python 3.8+
- Pandas, Jinja2, Matplotlib (see `pyproject.toml` for all dependencies)

## License
Internal use only.
