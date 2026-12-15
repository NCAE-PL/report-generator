# Components Overview

This page describes all built-in components available in Zefir Report Generator. Each component is designed to help you visualize and present your data in a clear and interactive way. For each component, you will find:
- A description of its purpose
- Example usage in Python
- Example HTML output
- A placeholder for a sample image (add your own screenshots to the `docs/img/` folder)

---

## TableComponent

**Purpose:**
Renders a Pandas DataFrame as an HTML table. Useful for presenting tabular data in reports.

**Parameters:**
- `input_data` (pd.DataFrame): DataFrame containing the data to be converted into an HTML table. Each column will be rendered as a table column, and each row as a table row.

**Python Example:**
```python
from report_generator.components.html_components.base_components.table_component import TableComponent
import pandas as pd

data = pd.DataFrame({
    "Name": ["A", "B", "C"],
    "Value": [10, 20, 30]
})
table_html = TableComponent.generate(data)
```

**HTML Output:**
```html
<table class="table">
  <thead>
    <tr>
      <th>Name</th><th>Value</th>
    </tr>
  </thead>
  <tbody>
    <tr><td>A</td><td>10</td></tr>
    <tr><td>B</td><td>20</td></tr>
    <tr><td>C</td><td>30</td></tr>
  </tbody>
</table>
```

**Sample Image:**
![TableComponent Example](img/table_example.png)

---

## BarPlotComponent

**Purpose:**
Creates interactive bar plots using Plotly. Supports grouping, stacking, and custom color mapping.

**Parameters:**
- `input_data` (pd.DataFrame): DataFrame containing the data to be plotted.
- `x_column` (str or list[str]): Column name(s) for the x-axis. Use a list for multi-indexed bars.
- `y_column` (str): Column name for the y-axis (values to plot).
- `type_column` (str, optional): Column name for grouping bars by type/category. If None, all bars are the same type.
- `unit` (str, optional): Unit of measurement for the y-axis (e.g., "MW"). Displayed in tooltips.
- `x_label` (str, optional): Custom label for the x-axis. If None, uses column name.
- `y_label` (str, optional): Custom label for the y-axis. If None, uses column name.
- `title` (str, optional): Title of the plot. If None, no title is shown.

**How to use:**
- Use `type_column` to split bars by category (e.g., technology, scenario).
- Use `unit` to show units in tooltips.
- Use `x_label`, `y_label`, and `title` for custom axis and plot labeling.

**Python Example:**
```python
from report_generator.components.html_components.base_components.bar_plot_component import BarPlotComponent
import pandas as pd

data = pd.DataFrame({
    "Year": [2020, 2021, 2022],
    "Value": [100, 150, 200],
    "Type": ["A", "B", "A"]
})
bar_html = BarPlotComponent.generate(
    data,
    x_column="Year",
    y_column="Value",
    type_column="Type",
    unit="MW",
    x_label="Year",
    y_label="Power (MW)",
    title="Installed Power by Year"
)
```

**HTML Output:**
Interactive Plotly bar chart embedded as HTML.

**Sample Image:**
![BarPlotComponent Example](img/bar_plot_example.png)

---

## AreaPlotComponent

**Purpose:**
Generates interactive area plots using Plotly. Useful for showing cumulative or stacked data over time.

**Parameters:**
- `input_data` (pd.DataFrame): DataFrame containing the data to be plotted.
- `x_column` (str): Column name for the x-axis (typically time or category).
- `y_column` (str): Column name for the y-axis (values to plot).
- `type_column` (str, optional): Column name for grouping areas by type/category. If None, all areas are the same type.
- `unit` (str, optional): Unit of measurement for the y-axis (e.g., "MW"). Displayed in tooltips.
- `x_label` (str, optional): Custom label for the x-axis. If None, uses column name.
- `y_label` (str, optional): Custom label for the y-axis. If None, uses column name.
- `title` (str, optional): Title of the plot. If None, no title is shown.

**How to use:**
- Use `type_column` to split areas by category (e.g., technology, scenario).
- Use `unit` to show units in tooltips.
- Use `x_label`, `y_label`, and `title` for custom axis and plot labeling.

**Python Example:**
```python
from report_generator.components.html_components.base_components.area_plot_component import AreaPlotComponent
import pandas as pd

data = pd.DataFrame({
    "Year": [2020, 2021, 2022],
    "Value": [100, 150, 200],
    "Type": ["A", "B", "A"]
})
area_html = AreaPlotComponent.generate(
    data,
    x_column="Year",
    y_column="Value",
    type_column="Type",
    unit="MW",
    x_label="Year",
    y_label="Power (MW)",
    title="Cumulative Power by Year"
)
```

**HTML Output:**
Interactive Plotly area chart embedded as HTML.

**Sample Image:**
![AreaPlotComponent Example](img/area_plot_example.png)

---

## LinePlotComponent

**Purpose:**
Creates interactive line plots using Plotly. Ideal for time series and trend analysis.

**Parameters:**
- `input_data` (pd.DataFrame): DataFrame containing the data to be plotted.
- `x_column` (str): Column name for the x-axis (typically time or category).
- `y_column` (str): Column name for the y-axis (values to plot).
- `type_column` (str, optional): Column name for grouping lines by type/category. If None, all lines are the same type.
- `unit` (str, optional): Unit of measurement for the y-axis (e.g., "MW"). Displayed in tooltips.
- `x_label` (str, optional): Custom label for the x-axis. If None, uses column name.
- `y_label` (str, optional): Custom label for the y-axis. If None, uses column name.
- `title` (str, optional): Title of the plot. If None, no title is shown.

**How to use:**
- Use `type_column` to split lines by category (e.g., scenario, technology).
- Use `unit` to show units in tooltips.
- Use `x_label`, `y_label`, and `title` for custom axis and plot labeling.

**Python Example:**
```python
from report_generator.components.html_components.base_components.line_plot_component import LinePlotComponent
import pandas as pd

data = pd.DataFrame({
    "Year": [2020, 2021, 2022],
    "Value": [100, 150, 200],
    "Scenario": ["Base", "Optimistic", "Pessimistic"]
})
line_html = LinePlotComponent.generate(
    data,
    x_column="Year",
    y_column="Value",
    type_column="Scenario",
    unit="MW",
    x_label="Year",
    y_label="Power (MW)",
    title="Scenario Comparison"
)
```

**HTML Output:**
Interactive Plotly line chart embedded as HTML.

**Sample Image:**
![LinePlotComponent Example](img/line_plot_example.png)

---

## PiePlotComponent

**Purpose:**
Generates interactive pie or sunburst plots using Plotly. Useful for visualizing proportions and hierarchical data.

**Parameters:**
- `input_data` (pd.DataFrame): DataFrame containing the data to be plotted.
- `x_column` (str or list[str]): Column name(s) for the hierarchical levels (for sunburst). For a simple pie chart, use a single column name.
- `y_column` (str): Column name for the values.
- `type_column` (str, optional): Column name for the type/category. If None, all slices are the same type.
- `unit` (str, optional): Unit of measurement for the values. Displayed in tooltips.
- `title` (str, optional): Title of the plot. If None, no title is shown.
- `legend_position` (str, optional): Position of the legend ("top_right", "top_left", "right"). Defaults to "right".
- `height` (int, optional): Height of the plot in pixels. Defaults to 400.

**How to use:**
- Use a single column for `x_column` to create a pie chart.
- Use a list of columns for `x_column` to create a sunburst chart (hierarchical breakdown).
- Use `type_column` to color slices by category.
- Use `unit` to show units in tooltips.
- Use `title` and `legend_position` for customization.

**Python Example:**
```python
from report_generator.components.html_components.base_components.pie_plot_component import PiePlotComponent
import pandas as pd

data = pd.DataFrame({
    "Category": ["A", "B", "C"],
    "Value": [10, 20, 30],
    "Type": ["X", "Y", "X"]
})
pie_html = PiePlotComponent.generate(
    data,
    x_column="Category",
    y_column="Value",
    type_column=None,
    unit="units",
    title="Pie Chart Example"
)
sunburst_html = PiePlotComponent.generate(
    data,
    x_column=["Type", "Category"],
    y_column="Value",
    type_column="Type",
    unit="units",
    title="Sunburst Example"
)
```

**HTML Output:**
Interactive Plotly pie or sunburst chart embedded as HTML.

**Sample Image:**
![PiePlotComponent Example](img/pie_plot_example.png)

---

## How to Add Your Own Images
Create a folder `docs/img/` and add screenshots of your rendered components. Update the image links above to point to your files.

---

## Advanced Usage
All components support customization via arguments. See the source code and docstrings for details on available options.

For more examples, see the template logic files in `report_generator/templates/`.

---

## See Also
- [USAGE.md](USAGE.md) – General usage and CLI instructions
- [TEMPLATES.md](TEMPLATES.md) – Guide to creating custom templates
