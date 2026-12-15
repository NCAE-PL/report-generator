from datetime import datetime
from pathlib import Path
from typing import Any

from report_generator.components.dataframe_components.excel_data_component import ExcelDataComponent
from report_generator.components.html_components.base_components.bar_plot_component import BarPlotComponent

from ..__config import BaseComponent

__all__ = ["BaseComponent"]


def build_component(input_dir: Path) -> dict[str, Any]:
    """
    Build the component for the cost plots in the ZdP scenarios comparison report.

    Args:
        input_dir (Path): The input directory containing scenario data.

    Returns:
        dict[str, Any]: A dictionary containing the context for the report generation.
        It includes cost data visualizations.

    """
    cost_data = BarPlotComponent.generate(
        input_data=ExcelDataComponent.load(
            input_file=input_dir / "total_cost/separate/Total system costs.xlsx",
            index_shift=datetime.now().year,
            scale=1e-3,
        ),
        x_column="Year",
        y_column="Value",
        type_column="Name",
        unit="mld PLN",
        x_label="Rok",
        y_label="Koszty, mld PLN",
        legend_position="top_right",
    )
    return {"cost_data": cost_data}
