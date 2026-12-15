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
        sheet_name="Zapotrzebowanie",
        skiprows=2,
    )
    df.columns = [
        "Rok",
        "Jednorodzinne_ee",
        "Jednorodzinne_heat",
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

    local_ee_df = df.set_index("Rok")[["Jednorodzinne_ee", "Wielorodzinne_ee", "Inne_ee"]].stack().reset_index()
    local_ee_df.columns = ["Rok", "Typ budynku", "Zapotrzebowanie na energię elektryczną [MWh]"]
    local_ee_df["Typ budynku"] = local_ee_df["Typ budynku"].apply(lambda x: x.replace("_ee", "").replace("_", " "))

    local_heat_df = df.set_index("Rok")[["Jednorodzinne_heat", "Wielorodzinne_heat", "Inne_heat"]].stack().reset_index()
    local_heat_df.columns = ["Rok", "Typ budynku", "Zapotrzebowanie na ciepło [MWh]"]
    local_heat_df["Typ budynku"] = local_heat_df["Typ budynku"].apply(
        lambda x: x.replace("_heat", "").replace("_", " ")
    )

    local_demand_plot = [
        {
            "title": "Energia elektryczna",
            "content": LinePlotComponent.generate(
                local_ee_df,
                x_column="Rok",
                y_column="Zapotrzebowanie na energię elektryczną [MWh]",
                type_column="Typ budynku",
                unit="MWh",
                x_label="Rok",
                y_label="Zapotrzebowanie [MWh]",
                legend_position="top_right",
            ),
        },
        {
            "title": "Ciepło",
            "content": LinePlotComponent.generate(
                local_heat_df,
                x_column="Rok",
                y_column="Zapotrzebowanie na ciepło [MWh]",
                type_column="Typ budynku",
                unit="MWh",
                x_label="Rok",
                y_label="Zapotrzebowanie [MWh]",
                legend_position="top_right",
            ),
        },
    ]

    return {
        "local_demand_plot": local_demand_plot,
    }
