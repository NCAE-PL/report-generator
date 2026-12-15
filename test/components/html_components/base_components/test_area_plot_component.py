import pandas as pd

from report_generator.components.html_components.base_components.area_plot_component import (
    AreaPlotComponent,
)


def test_area_plot_component_generate():
    df = pd.DataFrame(
        {
            "Year": [2020, 2021],
            "Name": ["A", "B"],
            "Value": [10, 20],
        }
    )
    html = AreaPlotComponent.generate(
        df,
        x_column="Year",
        y_column="Value",
        type_column="Name",
        unit="GWh",
        x_label="Year",
        y_label="Value",
    )
    assert isinstance(html, str)
    assert "<svg" in html or "plotly" in html or "img" in html
