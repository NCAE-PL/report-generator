from datetime import datetime
from pathlib import Path
from typing import Any

from report_generator.components.dataframe_components.excel_data_component import ExcelDataComponent
from report_generator.components.html_components.base_components.area_plot_component import AreaPlotComponent

from ..__config import BaseComponent

__all__ = ["BaseComponent"]


def build_component(input_dir: Path) -> dict[str, Any]:
    """
    Build the component for the installed capacity plots in the ZdP scenarios comparison report.

    Args:
        input_dir (Path): The input directory containing scenario data.

    Returns:
        dict[str, Any]: A dictionary containing the context for the report generation.
        It includes installed capacity data visualizations.

    """
    yearly_demand_data = []

    for file in (input_dir / "demand").glob("demand_*.xlsx"):
        yearly_demand_data.append(
            {
                "title": BaseComponent.get_translation(file.stem.removeprefix("demand_")),
                "content": AreaPlotComponent.generate(
                    input_data=ExcelDataComponent.load(
                        input_file=file,
                        index_shift=datetime.now().year,
                        scale=1e-3,
                    ),
                    x_column="Year",
                    y_column="Value",
                    type_column="Name" if "H2" not in file.stem else None,
                    unit="TWh",
                    x_label="Rok",
                    y_label="Zapotrzebowanie, TWh",
                    legend_position="top_right",
                ),
            }
        )

    return {"demand_data": yearly_demand_data}
