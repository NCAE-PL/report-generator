from pathlib import Path
from typing import Any

import pandas as pd

from report_generator.base_component import BaseComponent
from report_generator.components.html_components.base_components.pie_plot_component import PiePlotComponent
from report_generator.components.html_components.base_components.table_component import TableComponent

from ..__config import BASE_SCENARIO_NAME


def build_component(input_dir: Path) -> dict[str, Any]:
    """
    Build the component for the ZdP input params report.

    Args:
        input_dir (Path): The input directory containing scenario data.

    Returns:
        dict[str, Any]: A dictionary containing the context for the report generation.

    """
    base_capacity_data = {}

    df = pd.read_excel(input_dir / f"{BASE_SCENARIO_NAME}.xlsx", sheet_name="Moce bazowe")
    df["Typ technologii"] = df["Typ technologii"].ffill()

    df["Typ technologii"] = df["Typ technologii"].replace(
        {
            "Energia centralna": "Elektryczne",
            "Ciepło centralne": "Cieplne",
            "Kogeneracja centralna": "Kogeneracyjne",
        }
    )
    df["name"] = df["Type zefir"].apply(lambda x: BaseComponent.get_translation(x))
    df = df[df["Typ technologii"].isin(["Elektryczne", "Cieplne", "Kogeneracyjne"])]

    base_capacity_data["installed_power_plot"] = PiePlotComponent.generate(
        df[df["MOC"] > 0],
        x_column=["Typ technologii", "name"],
        y_column="MOC",
        unit="GW",
        type_column="name",
    )

    base_capacity_data["installed_capacity_plot"] = (
        PiePlotComponent.generate(
            df[df["Pojemność"] > 0],
            x_column=["Typ technologii", "name"],
            y_column="Pojemność",
            unit="GWh",
            type_column="name",
            height=180,
        )
        if df["Pojemność"].sum() > 0
        else "<p>Brak danych o magazynach energii.</p>"
    )

    base_capacity_data["data_table"] = [
        {
            "title": "Jednoski wytwórcze",
            "content": TableComponent.generate(
                df.loc[df["MOC"] > 0, ["name", "MOC", "Typ technologii"]]
                .groupby(["name", "Typ technologii"])
                .sum()
                .apply(lambda x: round(x, 2))
                .reset_index()
                .sort_values(["Typ technologii", "MOC"], ascending=False)
                .rename(columns={"name": "Technologia", "MOC": "Moc zainstalowana [GW]"})
            ),
        },
        {
            "title": "Jednoski magazynujące",
            "content": TableComponent.generate(
                df.loc[df["Pojemność"] > 0, ["name", "Pojemność", "Typ technologii"]]
                .groupby(["name", "Typ technologii"])
                .sum()
                .apply(lambda x: round(x, 2))
                .reset_index()
                .sort_values(["Typ technologii", "Pojemność"], ascending=False)
                .rename(columns={"name": "Technologia", "Pojemność": "Pojemność zainstalowana [GWh]"})
                if df["Pojemność"].sum() > 0
                else "<p>Brak danych o magazynach energii.</p>",
            ),
        },
    ]

    base_capacity_data["tot_installed_power"] = df["MOC"].sum()
    base_capacity_data["tot_installed_capacity"] = df["Pojemność"].sum()
    base_capacity_data["tot_kse_installed_power"] = df.loc[df["Typ technologii"] == "Elektryczne", "MOC"].sum()

    oze_names = [
        "5_1_wiatrowe_na_ladzie",
        "5_2_wiatrowe_na_morzu",
        "5_8_farmy_PV",
        "5_4_wodne",
    ]

    base_capacity_data["tot_kse_oze_power"] = df.loc[df["Type zefir"].isin(oze_names), "MOC"].sum()

    base_capacity_data["tot_kse_dispatchable_power"] = (
        base_capacity_data["tot_kse_installed_power"] - base_capacity_data["tot_kse_oze_power"]
    )

    return base_capacity_data
