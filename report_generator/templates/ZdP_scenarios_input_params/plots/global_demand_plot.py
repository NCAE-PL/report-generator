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

    global_demand_df = df[
        [
            "Rok",
            "Przemysl_ee",
            "Transport_ee",
            "Transport_lokalny_ee",
            "DataCenter_ee",
            "Hydrogen_ee",
            "Przemysl_number",
            "Transport_number",
            "Transport_lokalny_number",
            "DataCenter_number",
            "Hydrogen_number",
        ]
    ].copy()
    for aggr in ["Przemysl", "Transport", "Transport_lokalny", "DataCenter", "Hydrogen"]:
        global_demand_df[aggr + "_ee"] = global_demand_df[aggr + "_ee"] * global_demand_df[aggr + "_number"]

    global_demand_df.rename(
        columns={
            "Przemysl_ee": "Przemysł",
            "Transport_ee": "Transport publiczny",
            "Transport_lokalny_ee": "Transport lokalny",
            "DataCenter_ee": "Centra danych",
            "Hydrogen_ee": "Produkcja wodoru",
        },
        inplace=True,
    )

    global_demand_df = (
        global_demand_df.set_index("Rok")[
            ["Przemysł", "Transport publiczny", "Transport lokalny", "Centra danych", "Produkcja wodoru"]
        ]
        .stack()
        .reset_index()
    )
    global_demand_df.columns = ["Rok", "Sektor", "Zapotrzebowanie na energię elektryczną"]
    global_demand_df["Sektor"] = global_demand_df["Sektor"]

    global_demand_df["Zapotrzebowanie na energię elektryczną"] /= 1e3  # from GWh to TWh

    return {
        "local_demand_plot": LinePlotComponent.generate(
            global_demand_df,
            x_column="Rok",
            y_column="Zapotrzebowanie na energię elektryczną",
            type_column="Sektor",
            unit="TWh",
            x_label="Rok",
            y_label="Zapotrzebowanie [TWh]",
            legend_position="top_right",
        ),
    }
