import pandas as pd

from report_generator.components.html_components.base_components.table_component import (
    TableComponent,
)


def test_table_component_generate():
    df = pd.DataFrame(
        {
            "Year": [2020, 2021],
            "Name": ["A", "B"],
            "Value": [10, 20],
        }
    )
    html = TableComponent.generate(df)
    assert isinstance(html, str)
    assert "<table" in html
