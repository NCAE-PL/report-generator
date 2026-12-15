from pathlib import Path
from typing import Any

import pandas as pd

from report_generator.components.html_components.base_components.line_plot_component import LinePlotComponent

from ..__config import BASE_SCENARIO_NAME, GAS_FUELS, LIQUID_FUELS, SOLID_FUELS, TRANSLATIONS


def build_component(input_dir: Path) -> dict[str, Any]:
    """
    Build the component for the ZdP input params report.

    Args:
        input_dir (Path): The input directory containing scenario data.

    Returns:
        dict[str, Any]: A dictionary containing the context for the report generation.

    """
    df = pd.read_excel(
        input_dir / f"{BASE_SCENARIO_NAME}.xlsx", sheet_name="Ceny paliw", skiprows=[0, 2], skipfooter=1
    ).rename(columns={"ROK": "Rok"})

    df = df.rename(columns={"Zefir": "Rok"}).set_index("Rok").stack().reset_index()
    df.columns = ["Rok", "Fuel", "Cena paliwa"]
    df["Paliwo"] = df["Fuel"].apply(lambda x: TRANSLATIONS.get(x, x))

    df.loc[df["Fuel"].isin(SOLID_FUELS), "Cena paliwa"] *= 1e3  # from tys. PLN/T to PLN/T

    return {
        "fuels_data": [
            {
                "title": "Paliwa stałe",
                "content": LinePlotComponent.generate(
                    df[df["Fuel"].isin(SOLID_FUELS)],
                    x_column="Rok",
                    y_column="Cena paliwa",
                    type_column="Paliwo",
                    unit="PLN/t",
                    x_label="Rok",
                    y_label="Cena paliwa [PLN/T]",
                    legend_position="top_right",
                ),
            },
            {
                "title": "Paliwa gazowe",
                "content": LinePlotComponent.generate(
                    df[df["Fuel"].isin(GAS_FUELS)],
                    x_column="Rok",
                    y_column="Cena paliwa",
                    type_column="Paliwo",
                    unit="PLN/m3",
                    x_label="Rok",
                    y_label="Cena paliwa [PLN/m3]",
                    legend_position="top_right",
                ),
            },
            {
                "title": "Paliwa ciekłe",
                "content": LinePlotComponent.generate(
                    df[df["Fuel"].isin(LIQUID_FUELS)],
                    x_column="Rok",
                    y_column="Cena paliwa",
                    type_column="Paliwo",
                    unit="PLN/l",
                    x_label="Rok",
                    y_label="Cena paliwa [PLN/l]",
                    legend_position="top_right",
                ),
            },
        ]
    }
