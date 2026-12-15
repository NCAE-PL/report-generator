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
    Build the component for the generation plots in the ZdP scenarios comparison report.

    Args:
        input_dir (Path): The input directory containing scenario data.

    Returns:
        dict[str, Any]: A dictionary containing the context for the report generation.
        It includes generation data visualizations.

    """
    generation_data = []
    for energy_type in ENERGY_TYPES:
        energy_type_data = pd.DataFrame()
        for scenario_dir in input_dir.iterdir():
            file = scenario_dir / "generation/aggregated_generation" / f"gen_{energy_type}.xlsx"
            if file.exists():
                tmp = ExcelDataComponent.load(
                    file,
                    index_shift=datetime.now().year,
                )
                tmp["Scenario"] = scenario_dir.stem

                order = ["Energia zmarnowana (dump)"] + tmp["Name"].unique().tolist()
                tmp.loc[tmp["Name"].apply(lambda x: x.endswith("dump")), "Name"] = "Energia zmarnowana (dump)"
                tmp = tmp.groupby(["Scenario", "Name", "Year"], as_index=False).sum()

                tmp.sort_values(
                    by="Name",
                    key=lambda x: x.map(lambda x: order.index(x) if x in order else len(order)),  # noqa: B023
                    inplace=True,
                )

                energy_type_data = pd.concat(
                    [energy_type_data, tmp],
                    ignore_index=True,
                )
        generation_data.append(
            {
                "title": BaseComponent.get_translation(energy_type),
                "content": BarPlotComponent.generate(
                    energy_type_data,
                    x_column=["Scenario", "Year"],
                    y_column="Value",
                    type_column="Name",
                    unit="TWh",
                    x_label="Rok / Scenariusz",
                    y_label="Generacja, TWh",
                    legend_position="top_right",
                ),
            }
        )
    return {"yearly_generation": generation_data}
