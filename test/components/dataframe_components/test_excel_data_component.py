import pandas as pd

from report_generator.components.dataframe_components.excel_data_component import (
    ExcelDataComponent,
)


def test_excel_data_component_load(tmp_path):
    df = pd.DataFrame(
        {
            "Year": [2020, 2021],
            "A": [1, 2],
            "B": [0, 3],
        }
    )
    file = tmp_path / "test.xlsx"
    df.to_excel(file, index=False)
    result = ExcelDataComponent.load(file)
    assert not result.empty
    assert "Name" in result.columns
    assert "Value" in result.columns
    assert result["Value"].sum() > 0
