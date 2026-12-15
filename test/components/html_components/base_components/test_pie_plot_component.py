import pandas as pd
import pytest

from report_generator.components.html_components.base_components.pie_plot_component import PiePlotComponent


@pytest.fixture
def simple_df():
    return pd.DataFrame({"Category": ["A", "B", "C"], "Value": [10, 20, 30], "Type": ["X", "Y", "X"]})


def test_pie_plot_html_output(simple_df):
    html = PiePlotComponent.generate(
        input_data=simple_df,
        x_column="Category",
        y_column="Value",
        type_column=None,
        unit="units",
        title="Pie Chart Example",
        legend_position="right",
        height=400,
    )
    assert isinstance(html, str)
    assert "plotly" in html.lower()
    assert "Pie Chart Example" in html


def test_sunburst_plot_html_output(simple_df):
    html = PiePlotComponent.generate(
        input_data=simple_df,
        x_column=["Type", "Category"],
        y_column="Value",
        type_column="Type",
        unit="units",
        title="Sunburst Example",
        legend_position="top_right",
        height=350,
    )
    assert isinstance(html, str)
    assert "plotly" in html.lower()
    assert "Sunburst Example" in html
