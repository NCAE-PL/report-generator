from datetime import datetime
from pathlib import Path
from typing import Any

from report_generator.components.dataframe_components.excel_data_component import ExcelDataComponent
from report_generator.components.html_components.base_components.area_plot_component import AreaPlotComponent

from ..__config import GAS_FUELS, LIQUID_FUELS, SOLID_FUELS


def build_component(input_dir: Path) -> dict[str, Any]:
    """
    Build the component for the emissions plots in the ZdP scenarios comparison report.

    Args:
        input_dir (Path): The input directory containing scenario data.

    Returns:
        dict[str, Any]: A dictionary containing the context for the report generation.
        It includes emissions data visualizations.

    """
    fuel_consumption_data = [
        {
            "title": "Paliwa stałe",
            "content": AreaPlotComponent.generate(
                input_data=ExcelDataComponent.load(
                    input_file=input_dir / "fuel/fuel_usage.xlsx",
                    index_shift=datetime.now().year,
                    exclude_columns=GAS_FUELS + LIQUID_FUELS,
                    scale=1e-3,
                ),
                x_column="Year",
                y_column="Value",
                type_column="Name",
                unit="mln T",
                x_label="Rok",
                y_label="Zużycie paliwa, mln t",
                legend_position="top_right",
            ),
        },
        {
            "title": "Paliwa gazowe",
            "content": AreaPlotComponent.generate(
                input_data=ExcelDataComponent.load(
                    input_file=input_dir / "fuel/fuel_usage.xlsx",
                    index_shift=datetime.now().year,
                    exclude_columns=SOLID_FUELS + LIQUID_FUELS,
                    scale=1e-3,
                ),
                x_column="Year",
                y_column="Value",
                type_column="Name",
                unit="mld m3",
                x_label="Rok",
                y_label="Zużycie paliwa, mld m3",
                legend_position="top_right",
            ),
        },
        {
            "title": "Paliwa ciekłe",
            "content": AreaPlotComponent.generate(
                input_data=ExcelDataComponent.load(
                    input_file=input_dir / "fuel/fuel_usage.xlsx",
                    index_shift=datetime.now().year,
                    exclude_columns=SOLID_FUELS + GAS_FUELS,
                ),
                x_column="Year",
                y_column="Value",
                type_column="Name",
                unit="mln l",
                x_label="Rok",
                y_label="Zużycie paliwa, mln l",
                legend_position="top_right",
            ),
        },
    ]
    return {"fuel_data": fuel_consumption_data}
