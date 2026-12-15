# Zefir Report Generator

Project developed and maintained by **NCAE**.

---

## 📖 Description

**Zefir Report Generator** is a Python library for generating analytical reports based on energy data.

The project automates the creation of HTML reports using customizable templates and reusable visualization components.

Main features:
- Automated HTML report generation.
- Customizable report templates.
- Support for reusable HTML components.
- Data visualization using tables, bar charts, area charts, and line charts.
- Command-line interface for report generation.

---

## 🚀 Installation

### Standard

    pip install .

### With test dependencies

    pip install .[test]

---

## ⚙️ Usage

Generate a report using the command-line interface:

    generate_report --template <template_name> --input-dir <input_data_path> --output-dir <output_path>

Example:

    generate_report --template 5_cities_analysis --input-dir data/ --output-dir report/

---

## 📚 Documentation

Project documentation is available here:

- 📖 Usage and configuration: `docs/USAGE.md`
- 🎨 Template development: `docs/TEMPLATES.md`
- 📊 Components reference: `docs/COMPONENTS.md`

Documentation covers:
- Installation and usage.
- Template directory structure and customization.
- HTML and Python template logic.
- Partials and includes.
- Rendering logic and entry points.
- Built-in visualization components and their parameters.

---

## 🧪 Testing

Run all tests using:

    pytest

Run tests from a specific module or directory:

    pytest test/components/html_components/base_components/

Pytest automatically discovers tests in the `test/` directory.

Test configuration is defined in `pyproject.toml`.

---

## 🤝 Contributing

To maintain code quality and consistency, follow the project's formatting and linting conventions.

### Code quality

- **ruff** – linting and code formatting.
  - Line length: 120 characters.
  - Autofix enabled.

Additional recommended tools:
- **mypy** – static type checking.
- **bandit** – security analysis.
- **pydocstyle** – docstring style checking.

### Pre-commit hooks

Install pre-commit:

    pip install pre-commit

Enable hooks:

    pre-commit install

Run hooks manually on all files:

    pre-commit run --all-files

Configuration is available in:
- `pyproject.toml`
- `.pre-commit-config.yaml`

---

## 🔒 License

This project is licensed under the **MIT License**.

Copyright (c) NCAE.

---

## 🏢 Ownership

This repository and its contents are owned and maintained by **NCAE**.

---

## 📬 Contact

For questions or support, contact the project maintainers.
