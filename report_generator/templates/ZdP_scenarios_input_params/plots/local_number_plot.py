from pathlib import Path
from typing import Any

import pandas as pd

from report_generator.components.html_components.base_components.bar_plot_component import (
    BarPlotComponent,
)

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
        sheet_name="Zapotrzebowanie",
        skiprows=2,
        skipfooter=1,
    )
    df.columns = [
        "Rok",
        "Jednoridzinne_ee",
        "Jednoridzinne_heat",
        "Jednorodzinne_number",
        "Wielorodzinne_ee",
        "Wielorodzinne_heat",
        "Wielorodzinne_number",
        "Inne_ee",
        "Inne_heat",
        "Inne_number",
        "Przemysl_ee",
        "Przemysl_number",
        "Transport_ee",
        "Transport_number",
        "Transport_lokalny_ee",
        "Transport_lokalny_number",
        "DataCenter_ee",
        "DataCenter_number",
        "Hydrogen_ee",
        "Hydrogen_number",
    ]

    local_objects_number_df = (
        df.set_index("Rok")[["Jednorodzinne_number", "Wielorodzinne_number", "Inne_number"]].stack().reset_index()
    )
    local_objects_number_df.columns = ["Rok", "Typ budynku", "Liczba obiektów"]
    local_objects_number_df["Typ budynku"] = local_objects_number_df["Typ budynku"].apply(
        lambda x: x.replace("_number", "").replace("_", " ")
    )

    return {
        "local_number_plot": BarPlotComponent.generate(
            local_objects_number_df,
            x_column="Rok",
            y_column="Liczba obiektów",
            type_column="Typ budynku",
            unit="tys. obiektów",
            x_label="Rok",
            y_label="Liczba obiektów [tys.]",
            legend_position="top_right",
        ),
    }
