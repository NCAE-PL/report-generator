import pandas as pd

from report_generator.components.html_components.base_components.line_plot_component import LinePlotComponent


def test_line_plot_component_generate_basic():
    df = pd.DataFrame(
        {
            "Year": [2020, 2021, 2022],
            "Value": [100, 150, 200],
        }
    )
    html = LinePlotComponent.generate(
        df,
        x_column="Year",
        y_column="Value",
    )
    assert isinstance(html, str)
    assert "plotly" in html or "svg" in html or "img" in html


def test_line_plot_component_generate_with_type():
    df = pd.DataFrame(
        {
            "Year": [2020, 2021, 2022, 2020, 2021, 2022],
            "Value": [100, 150, 200, 110, 160, 210],
            "Scenario": ["Base", "Base", "Base", "Alt", "Alt", "Alt"],
        }
    )
    html = LinePlotComponent.generate(
        df,
        x_column="Year",
        y_column="Value",
        type_column="Scenario",
        unit="MW",
        x_label="Year",
        y_label="Power (MW)",
        title="Scenario Comparison",
    )
    assert isinstance(html, str)
    assert "plotly" in html or "svg" in html or "img" in html
