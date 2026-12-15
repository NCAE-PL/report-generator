from datetime import datetime
from pathlib import Path
from typing import Any

import pandas as pd

from report_generator.base_component import BaseComponent
from report_generator.components.dataframe_components.excel_data_component import ExcelDataComponent
from report_generator.components.html_components.base_components.bar_plot_component import BarPlotComponent

from ..__config import ENERGY_TYPES


def build_component(input_dir: Path) -> dict[str, Any]:
    """
    Build the component for the installed capacity plots in the ZdP scenarios comparison report.

    Args:
        input_dir (Path): The input directory containing scenario data.

    Returns:
        dict[str, Any]: A dictionary containing the context for the report generation.
        It includes installed capacity data visualizations.

    """
    installed_capacity_data = []

    for energy_type in ENERGY_TYPES:
        energy_type_data = pd.DataFrame()
        for scenario_dir in input_dir.iterdir():
            file = scenario_dir / "installed_capacity" / f"agg_{energy_type}_installed_capacity.xlsx"
            if file.exists():
                tmp = ExcelDataComponent.load(file, index_shift=datetime.now().year)
                tmp["Scenario"] = scenario_dir.stem
                energy_type_data = pd.concat(
                    [energy_type_data, tmp],
                    ignore_index=True,
                )

        installed_capacity_data.append(
            {
                "title": BaseComponent.get_translation(energy_type),
                "content": BarPlotComponent.generate(
                    energy_type_data,
                    x_column=["Scenario", "Year"],
                    y_column="Value",
                    type_column="Name",
                    unit="GW",
                    x_label="Rok / Scenariusz",
                    y_label="Moc zainstalowana, GW",
                    legend_position="top_right",
                ),
            }
        )

    return {"installed_capacity": installed_capacity_data}
