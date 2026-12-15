from datetime import datetime
from pathlib import Path
from typing import Any

from report_generator.components.dataframe_components.excel_data_component import ExcelDataComponent
from report_generator.components.html_components.base_components.bar_plot_component import BarPlotComponent

from ..__config import BaseComponent


def build_component(input_dir: Path) -> dict[str, Any]:
    """
    Build the component for the installed capacity plots in the ZdP scenarios comparison report.

    Args:
        input_dir (Path): The input directory containing scenario data.

    Returns:
        dict[str, Any]: A dictionary containing the context for the report generation.
        It includes installed capacity data visualizations.

    """
    installed_capacity_data = [
        {
            "title": BaseComponent.get_translation(file.stem.removeprefix("agg_").removesuffix("_installed_capacity")),
            "content": BarPlotComponent.generate(
                input_data=ExcelDataComponent.load(
                    input_file=file,
                    index_shift=datetime.now().year,
                    exclude_columns=["KSE", "DISTRICT_HEATING"],
                ),
                x_column="Year",
                y_column="Value",
                type_column="Name",
                unit="GW",
                x_label="Rok",
                y_label="Zainstalowana moc, GW",
                legend_position="top_right",
            ),
        }
        for file in (input_dir / "installed_capacity").glob("agg_*.xlsx")
    ]

    return {"installed_capacity": installed_capacity_data}
