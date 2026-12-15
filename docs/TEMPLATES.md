# Creating Custom Templates

This guide explains how to create your own report templates for Zefir Report Generator. Custom templates allow you to fully control the structure, logic, and appearance of generated reports.

## Overview
A template is a directory inside `report_generator/templates/` containing HTML files (Jinja2 templates) and optional Python files with logic for preparing data for rendering.

## Template Directory Structure
Each template should be placed in its own subdirectory, e.g.:

```
report_generator/templates/my_report/
    index.html
    index.py
    summary.html
    summary.py
    __partial.html
```

- **HTML files**: Main report pages (e.g. `index.html`, `summary.html`).
- **Python files**: For each HTML file, you can provide a `.py` file with the same name. It must define a function `build_component(input_dir: Path) -> dict`.
- **Files starting with `__`**: These are skipped during rendering and can be used for Jinja2 partials (e.g. `{% include "__partial.html" %}`).

## Step-by-Step: Creating a Template

### 1. Create the Template Directory
Create a new folder inside `report_generator/templates/` with your template name.

### 2. Add HTML Files
Write your Jinja2 HTML templates. Example:

```html
<!-- index.html -->
<html>
<body>
    <h1>My Custom Report</h1>
    {{ table|safe }}
</body>
</html>
```

### 3. Add Python Logic Files
For each HTML file, create a `.py` file with the same name. It must define:

```python
from pathlib import Path
from report_generator.components.html_components.base_components.table_component import TableComponent

def build_component(input_dir: Path):
    # Load and process your data here
    data = ...
    table = TableComponent.generate(data)
    return {"table": table}
```

### 4. Use Partials and Includes
To create reusable template fragments, add files starting with `__` (e.g. `__partial.html`). These are not rendered as standalone pages, but can be included in other templates:

```html
{% include "__partial.html" %}
```

### 5. Rendering Logic
- The generator finds all HTML files in your template directory.
- Files starting with `__` are skipped.
- For each HTML file, if a corresponding `.py` file exists, its `build_component` function is called with the input data directory.
- The returned dictionary is used as the context for rendering the Jinja2 template.
- The rendered HTML is saved to the output directory.

## Example Directory Layout
```
report_generator/templates/my_report/
    index.html
    index.py
    summary.html
    summary.py
    __partial.html
```

## Tips
- Use Jinja2 features like `{% include %}` and `{% import %}` for modular templates.
- Use Python logic files to prepare and format data for your templates.
- Use files starting with `__` for reusable template fragments.

## Entry Point Usage
After installing the package, generate a report with your template:

```
generate_report --template my_report --input-dir <input_data_path> --output-dir <output_path>
```

## See Also
- [USAGE.md](USAGE.md) – General usage and CLI instructions

