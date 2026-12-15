from pathlib import Path
from typing import Any

import pandas as pd

from report_generator.components.html_components.base_components.bar_plot_component import (
    BarPlotComponent,
)
from report_generator.components.html_components.base_components.line_plot_component import LinePlotComponent
from report_generator.components.html_components.base_components.table_component import TableComponent

from ..__config import BASE_SCENARIO_NAME, GAS_FUELS, LIQUID_FUELS, SOLID_FUELS, TRANSLATIONS


def build_component(input_dir: Path) -> dict[str, Any]:
    """
    Build the component for the ZdP input params report.

    Args:
        input_dir (Path): The input directory containing scenario data.

    Returns:
        dict[str, Any]: A dictionary containing the context for the report generation.

    """
    gas_fuels = GAS_FUELS
    liquid_fuels = LIQUID_FUELS
    solid_fuels = SOLID_FUELS

    constraints_data = {
        "fuel_limits": "Brak ograniczeń w zużyciu paliw.",
        "emission_limits": (
            "<div style='height: 400px; display: flex; align-items: center; justify-content: center;'>"
            "<p>Brak ograniczeń emisji.</p></div>"
        ),
        "capacity_additions": "Brak ograniczeń w przyrostach mocy.",
        "implementation_timeline": "Brak ograniczeń w czasie wdrożenia nowych jednostek.",
        "summary_table": "Brak dodatkowych ograniczeń.",
    }

    df = pd.read_excel(
        input_dir / f"{BASE_SCENARIO_NAME}.xlsx",
        sheet_name="Ograniczenia techniczne",
    )

    constraints_data["capacity_additions"] = TableComponent.generate(
        pd.concat(
            [
                df[df["Maksymalne tempo zmiany"] != 5][["Nazwa technologii", "Maksymalne tempo zmiany"]].rename(
                    columns={
                        "Nazwa technologii": "Technologia",
                        "Maksymalne tempo zmiany": "Maksymalne tempo zmiany [GW/rok]",
                    }
                ),
                pd.DataFrame([{"Technologia": "Pozostałe", "Maksymalne tempo zmiany [GW/rok]": 5}]),
            ]
        )
    )

    constraints_data["capacity_constraints"] = [
        {
            "title": "Moc minimalna",
            "content": BarPlotComponent.generate(
                df[df["Minimalna moc"] != 0],
                x_column="Nazwa technologii",
                y_column="Minimalna moc",
                type_column="Nazwa technologii",
                unit="GW",
                title="Moc minimalna [GW]",
                legend_position="hidden",
            )
            if df["Minimalna moc"].sum() > 0
            else (
                "<div style='height: 400px; display: flex; align-items: center; justify-content: center;'>"
                "<p>Brak ograniczeń mocy minimalnej.</p></div>"
            ),
        },
        {
            "title": "Moc maksymalna",
            "content": BarPlotComponent.generate(
                df[df["Maksymalna moc"] != 999],
                x_column="Nazwa technologii",
                y_column="Maksymalna moc",
                type_column="Nazwa technologii",
                unit="GW",
                title="Moc maksymalna [GW]",
                legend_position="hidden",
            ),
        },
    ]

    df = pd.read_excel(
        input_dir / f"{BASE_SCENARIO_NAME}.xlsx", sheet_name="Dostępność paliw", skiprows=[0, 2], skipfooter=1
    ).rename(columns={"ROK": "Rok"})
    df = df.rename(columns={"Zefir": "Rok"}).set_index("Rok").stack().reset_index()
    df.columns = ["Rok", "Paliwo", "Dostępność paliwa"]
    df = df[df["Dostępność paliwa"] != 999999]  # filter out unrealistic values
    df.loc[df["Paliwo"].isin(solid_fuels), "Dostępność paliwa"] /= 1e3  # from tys. T to mln. T
    df["Paliwo_PL"] = df["Paliwo"].apply(lambda x: TRANSLATIONS.get(x, x))

    constraints_data["fuel_limits"] = []

    if df["Paliwo"].isin(solid_fuels).any():
        constraints_data["fuel_limits"].append(
            {
                "title": "Paliwa stałe",
                "content": LinePlotComponent.generate(
                    df[df["Paliwo"].isin(solid_fuels)],
                    x_column="Rok",
                    y_column="Dostępność paliwa",
                    type_column="Paliwo_PL",
                    unit="t",
                    x_label="Rok",
                    y_label="Dostępność paliwa [mln. t]",
                    legend_position="top_right",
                ),
            },
        )

    if df["Paliwo"].isin(gas_fuels).any():
        constraints_data["fuel_limits"].append(
            {
                "title": "Paliwa gazowe",
                "content": LinePlotComponent.generate(
                    df[df["Paliwo"].isin(gas_fuels)],
                    x_column="Rok",
                    y_column="Dostępność paliwa",
                    type_column="Paliwo_PL",
                    unit="m3",
                    x_label="Rok",
                    y_label="Dostępność paliwa [mln. m3]",
                    legend_position="top_right",
                ),
            },
        )

    if df["Paliwo"].isin(liquid_fuels).any():
        constraints_data["fuel_limits"].append(
            {
                "title": "Paliwa ciekłe",
                "content": LinePlotComponent.generate(
                    df[df["Paliwo"].isin(liquid_fuels)],
                    x_column="Rok",
                    y_column="Dostępność paliwa",
                    type_column="Paliwo_PL",
                    unit="l",
                    x_label="Rok",
                    y_label="Dostępność paliwa [mln. l]",
                    legend_position="top_right",
                ),
            },
        )

    return constraints_data
