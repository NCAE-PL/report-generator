from datetime import datetime
from pathlib import Path
from typing import Any

import pandas as pd

from report_generator.components.dataframe_components.excel_data_component import ExcelDataComponent
from report_generator.components.html_components.base_components.line_plot_component import LinePlotComponent


def build_component(input_dir: Path) -> dict[str, Any]:
    """
    Build the component for the emissions plots in the ZdP scenarios comparison report.

    Args:
        input_dir (Path): The input directory containing scenario data.

    Returns:
        dict[str, Any]: A dictionary containing the context for the report generation.
        It includes emissions data visualizations.

    """
    em_data = pd.DataFrame()
    for scenario_dir in input_dir.iterdir():
        file = scenario_dir / "emissions" / "emissions.xlsx"
        if file.exists():
            tmp = ExcelDataComponent.load(
                file,
                index_shift=datetime.now().year,
                scale=1e-3,
            )
            tmp["Scenario"] = scenario_dir.stem

            em_data = pd.concat(
                [em_data, tmp],
                ignore_index=True,
            )

    emissions_data = LinePlotComponent.generate(
        em_data,
        x_column="Year",
        y_column="Value",
        type_column="Scenario",
        unit="tys. T",
        x_label="Rok",
        y_label="Emisje CO2, tys. T",
        legend_position="top_right",
    )
    return {"emissions_data": emissions_data}
