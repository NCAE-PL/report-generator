from pathlib import Path
from typing import Any

import pandas as pd

from report_generator.components.html_components.base_components.line_plot_component import LinePlotComponent

from ..__config import BASE_SCENARIO_NAME


def build_component(input_dir: Path) -> dict[str, Any]:
    """
    Build the component for the ZdP input params report.

    Args:
        input_dir (Path): The input directory containing scenario data.

    Returns:
        dict[str, Any]: A dictionary containing the context for the report generation.

    """
    df = pd.read_excel(
        input_dir / f"{BASE_SCENARIO_NAME}.xlsx",
        sheet_name="Opłaty emisyjne",
        usecols="A:C",
    )
    df.columns = ["Rok", "ETS1", "ETS2"]
    df = df.set_index("Rok").stack().reset_index()
    df.columns = ["Rok", "Emisja", "Koszt emisji"]

    return {
        "emissions_data": LinePlotComponent.generate(
            df,
            x_column="Rok",
            y_column="Koszt emisji",
            type_column="Emisja",
            unit="PLN/T",
            x_label="Rok",
            y_label="Koszt emisji [PLN/T]",
            legend_position="top_right",
            height=300,
        )
    }
