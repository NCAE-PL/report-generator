from datetime import datetime
from pathlib import Path
from typing import Any

import pandas as pd

from report_generator.components.dataframe_components.excel_data_component import ExcelDataComponent
from report_generator.components.html_components.base_components.bar_plot_component import BarPlotComponent
from report_generator.components.html_components.base_components.line_plot_component import LinePlotComponent

from ..__config import TRANSLATIONS


def build_component(input_dir: Path) -> dict[str, Any]:
    """
    Build the component for the cost plots in the ZdP scenarios comparison report.

    Args:
        input_dir (Path): The input directory containing scenario data.

    Returns:
        dict[str, Any]: A dictionary containing the context for the report generation.
        It includes cost data visualizations.

    """
    cost_df = pd.DataFrame()
    total_cost_df = pd.DataFrame()
    for scenario_dir in input_dir.iterdir():
        file = scenario_dir / "total_cost" / "separate" / "Total system costs.xlsx"
        if file.exists():
            tmp = ExcelDataComponent.load(file, index_shift=datetime.now().year)
            tmp["Scenario"] = scenario_dir.stem
            tmp["Name"] = tmp["Name"].apply(lambda x: TRANSLATIONS.get(x, x))

            cost_df = pd.concat(
                [cost_df, tmp],
                ignore_index=True,
            )

        file = scenario_dir / "total_cost" / "cumulative" / "Total increasing sum.xlsx"
        if file.exists():
            tmp = ExcelDataComponent.load(file, index_shift=datetime.now().year, scale=1e-3)
            tmp["Scenario"] = scenario_dir.stem

            total_cost_df = pd.concat(
                [total_cost_df, tmp],
                ignore_index=True,
            )

    cost_data = [
        {
            "title": "Skumulowane koszty całkowite",
            "content": LinePlotComponent.generate(
                total_cost_df,
                x_column="Year",
                y_column="Value",
                type_column="Scenario",
                unit="bln PLN",
                x_label="Rok",
                y_label="Koszty, bln PLN",
                legend_position="top_right",
            ),
        },
        {
            "title": "Koszty roczne z podziałem na kategorie",
            "content": BarPlotComponent.generate(
                cost_df,
                x_column=["Year", "Scenario"],
                y_column="Value",
                type_column="Name",
                x_label="Rok / Scenariusz",
                y_label="Koszty, mld PLN",
                legend_position="top_right",
            ),
        },
    ]
    return {"cost_data": cost_data}
