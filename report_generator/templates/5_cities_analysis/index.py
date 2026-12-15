from datetime import datetime
from pathlib import Path
from typing import Any

from report_generator.base_component import BaseComponent
from report_generator.components.dataframe_components.excel_data_component import (
    ExcelDataComponent,
)
from report_generator.components.html_components.base_components.area_plot_component import (
    AreaPlotComponent,
)
from report_generator.components.html_components.base_components.bar_plot_component import (
    BarPlotComponent,
)
from report_generator.components.html_components.base_components.table_component import (
    TableComponent,
)

BaseComponent.TRANSLATIONS = {
    "ENS": "Energia niedostarczona",
    "BIOMETAN": "Biometan",
    "WASTE_DH": "Spalanie odpadów",
    "GAS_DH": "Gaz (ciepłownia)",
    "GAS_NDH": "Gaz (indywidualne)",
    "OIL_DH": "Olej opałowy",
    "COAL_DH": "Węgiel (ciepłownia)",
    "COAL_NDH": "Węgiel (indywidualne)",
    "COLD_ENS_VIRTUAL_FUEL": "Chłód (wirtualne paliwo)",
    # Energy types
    "COLD_INNER": "Chłód",
    "EE_INNER": "Energia elektryczna",
    "HEAT_INNER": "Ciepło",
    "EE_OUTER": "Energia elektryczna (KSE)",
    "HEAT_OUTER": "Ciepło (system ciepłowniczy)",
    "HEAT_INNER_V": "Ciepło (5. generacja)",
    # Aggregates
    "B2_I": "Jednorodzinne",
    "B2_II": "Jednorodzinne",
    "B2_III": "Jednorodzinne",
    "B2_IV": "Jednorodzinne",
    "B5_I": "Wielorodzinne",
    "B5_II": "Wielorodzinne",
    "B5_III": "Wielorodzinne",
    "B5_IV": "Wielorodzinne",
    "B6_I": "Usługi + Handel",
    "B6_II": "Usługi + Handel",
    "B6_III": "Usługi + Handel",
    "B6_IV": "Usługi + Handel",
    "B8_I": "Biurowe",
    "B8_II": "Biurowe",
    "B8_III": "Biurowe",
    "B8_IV": "Biurowe",
    "POZOSTALE": "Inne",
}


BaseComponent.ORDER = [
    "Centralny PTES",
    "Centralny TTES",
    "Magazyn energii",
    "Magazyn ciepła",
    "Magazyn chłodu",
    "ENS chłód",
    "inny",
    "Instalacja PV",
    "Pompa ciepła powietrze",
    "Pompa ciepła gruntowa",
    "Pompa ciepła",
    "Klimatyzator",
    "Buster",
    "Elektrociepłownia biometan",
    "Elektrociepłownia biomasa",
    "Elektrociepłownia CCGT",
    "Elektrociepłownia śmieci",
    "Sieć 5 gen",
    "Sieć 3 gen",
    "Sieć elektr",
    "KSE",
    "Ciepłownia gaz",
    "Ciepłownia olej",
    "Ciepłownia węgiel",
    "Elektrociepłownia węgiel",
    "Kocioł elektrodowy",
    "Grzałka elektryczna",
    "Piec gazowy",
    "Piec węglowy",
    "Docieplenie",
    "Doszczelnienie",
    # Fuel types
    "BIOMETAN",
    "WASTE_DH",
    "GAS_DH",
    "GAS_NDH",
    "OIL_DH",
    "COAL_DH",
    "COAL_NDH",
    "COLD_ENS_VIRTUAL_FUEL",
]

BaseComponent.COLOR_MAP = {
    # Colors for unit types
    "Instalacja PV": "#FFD700",  # słoneczny, złoty
    "Pompa ciepła powietrze": "#98C1D9",  # jasnoniebieski
    "Pompa ciepła gruntowa": "#82B29A",  # ziemisty zielonkawy
    "Pompa ciepła": "#7FB3B0",  # neutralny chłodny
    "Klimatyzator": "#A8DADC",  # chłodny niebieski
    "Buster": "#CCCCCC",  # neutralny szary
    "Docieplenie": "#D9D9D9",  # jasny szary
    "Doszczelnienie": "#BFBFBF",  # ciemniejszy szary
    "Elektrociepłownia biometan": "#50A684",  # zielonkawy – biometan
    "Elektrociepłownia biomasa": "#8C6D3F",  # brąz – biomasa
    "Elektrociepłownia CCGT": "#4A90E2",  # gaz nowoczesny
    "Elektrociepłownia śmieci": "#B59F3B",  # żółtawy – waste-to-energy
    "Sieć 5 gen": "#999999",  # szary
    "Sieć 3 gen": "#AAAAAA",  # nieco jaśniejszy
    "Sieć elektr": "#BBBBBB",  # jeszcze jaśniejszy
    "KSE": "#7C4C00",  # lignit/brązowy węgiel
    "Ciepłownia gaz": "#357ABD",  # gaz systemowy
    "Ciepłownia olej": "#A63E26",  # ciemnoczerwony – olej
    "Ciepłownia węgiel": "#333333",  # czarny – DH coal
    "Elektrociepłownia węgiel": "#444444",  # ciemnoszary – NDH coal
    "Kocioł elektrodowy": "#6699CC",  # elektryczny – niebieskawy
    "Grzałka elektryczna": "#66AACC",  # elektryczny – jasny niebieski
    "Piec gazowy": "#4A90E2",  # niebieski – gaz
    "Piec węglowy": "#555555",  # ciemny szary
    "ENS chłód": "#B0E0E6",  # pastelowo niebieski – chłód
    "inny": "#888888",
    "Centralny PTES": "#DAA520",  # złotobrązowy – pasuje do magazynowania ciepła w wodzie
    "Centralny TTES": "#CD5C5C",  # ceglastoczerwony – pasuje do gruntowego magazynu termicznego
    "Magazyn energii": "#6A5ACD",  # stalowofioletowy – pasuje do baterii/elektrochemii
    "Magazyn ciepła": "#F4A261",  # ciepły pomarańcz – pasuje do magazynowania termicznego
    "Magazyn chłodu": "#87CEEB",  # jasnoniebieski – lekki, chłodny odcień
    # Colors for fuel types
    "BIOMETAN": "#50A684",  # zielony – biometan (odnawialny gaz)
    "WASTE_DH": "#B59F3B",  # żółtawy – odpady (waste-to-energy)
    "GAS_DH": "#357ABD",  # gaz – ciepłowniczy
    "GAS_NDH": "#4A90E2",  # gaz – poza systemem
    "OIL_DH": "#A63E26",  # olej opałowy – czerwony
    "COAL_DH": "#333333",  # węgiel – DH (ciepłownie)
    "COAL_NDH": "#444444",  # węgiel – NDH (indywidualne)
    "COLD_ENS_VIRTUAL_FUEL": "#B0E0E6",  # chłód – wirtualne paliwo (jasnoniebieski)
    # Colors for costs
    "capex": "#4A90E2",
    "opex": "#7ED321",
    "fuel": "#D35400",
    "emissions": "#B03A2E",
    "transmission": "#A569BD",
}

SOLID_FUELS = ["COAL_DH", "COAL_NDH", "biomasa_DH", "biomasa_NDH", "waste_DH"]
GAS_FUELS = ["biometan", "GAS_DH", "GAS_NDH", "biometan_DH", "biometan_NDH"]
LIQUID_FUELS = ["OIL_DH", "OIL_NDH", "olej_DH", "olej_NDH"]


def build_component(input_dir: Path) -> dict[str, Any]:
    """
    Build the context for the report.

    Returns:
        dict[str, Any]: A dictionary containing the context for the report.
    This includes yearly demand data, installed capacity data, yearly generation data,
    fuel consumption data, emission data, cost data, hourly generation data,
    fraction data, and ENS data.

    """
    yearly_demand_data = []

    for file in (input_dir / "demand").glob("demand_*.xlsx"):
        yearly_demand_data.append(
            {
                "title": BaseComponent.get_translation(file.stem.removeprefix("demand_")),
                "content": AreaPlotComponent.generate(
                    input_data=ExcelDataComponent.load(
                        input_file=file,
                        index_shift=datetime.now().year,
                        scale=1e-3,
                    ),
                    x_column="Year",
                    y_column="Value",
                    type_column="Name" if "H2" not in file.stem else None,
                    unit="GWh",
                    x_label="Rok",
                    y_label="Zapotrzebowanie, GWh",
                ),
            }
        )

    installed_capacity_data = [
        {
            "title": BaseComponent.get_translation(file.stem.removeprefix("agg_").removesuffix("_installed_capacity")),
            "content": BarPlotComponent.generate(
                input_data=ExcelDataComponent.load(
                    input_file=file,
                    index_shift=datetime.now().year,
                    exclude_columns=["KSE", "DISTRICT_HEATING"],
                ),
                x_column="Year",
                y_column="Value",
                type_column="Name",
                unit="MW",
                x_label="Rok",
                y_label="Zainstalowana moc, MW",
            ),
        }
        for file in (input_dir / "installed_capacity").glob("agg_*.xlsx")
    ]

    yearly_generation_data = []

    for file in (input_dir / "generation/aggregated_generation").glob("gen_*.xlsx"):
        df = ExcelDataComponent.load(
            input_file=file,
            index_shift=datetime.now().year,
        )
        order = ["Energia zmarnowana (dump)"] + df["Name"].unique().tolist()
        df.loc[df["Name"].apply(lambda x: x.endswith("_dump")), "Name"] = "Energia zmarnowana (dump)"
        df = df.groupby(["Year", "Name"], as_index=False).sum()

        df.sort_values(
            by="Name",
            key=lambda x: x.map(lambda x: order.index(x) if x in order else len(order)),  # noqa: B023
            inplace=True,
        )

        yearly_generation_data.append(
            {
                "title": BaseComponent.get_translation(file.stem.strip("gen_")),
                "content": AreaPlotComponent.generate(
                    input_data=df,
                    x_column="Year",
                    y_column="Value",
                    type_column="Name",
                    unit="GWh",
                    x_label="Rok",
                    y_label="Generacja, GWh",
                ),
            }
        )

    fuel_consumption_data = [
        {
            "title": "Paliwa stałe",
            "content": AreaPlotComponent.generate(
                input_data=ExcelDataComponent.load(
                    input_file=input_dir / "fuel/fuel_usage.xlsx",
                    index_shift=datetime.now().year,
                    exclude_columns=GAS_FUELS + LIQUID_FUELS,
                    scale=1e-3,
                ),
                x_column="Year",
                y_column="Value",
                type_column="Name",
                unit="tys. T",
                x_label="Rok",
                y_label="Zużycie paliwa, tys. T",
            ),
        },
        {
            "title": "Paliwa gazowe",
            "content": AreaPlotComponent.generate(
                input_data=ExcelDataComponent.load(
                    input_file=input_dir / "fuel/fuel_usage.xlsx",
                    index_shift=datetime.now().year,
                    exclude_columns=SOLID_FUELS + LIQUID_FUELS,
                    scale=1e-3,
                ),
                x_column="Year",
                y_column="Value",
                type_column="Name",
                unit="mln m3",
                x_label="Rok",
                y_label="Zużycie paliwa, mln m3",
            ),
        },
        {
            "title": "Paliwa ciekłe",
            "content": AreaPlotComponent.generate(
                input_data=ExcelDataComponent.load(
                    input_file=input_dir / "fuel/fuel_usage.xlsx",
                    index_shift=datetime.now().year,
                    exclude_columns=SOLID_FUELS + GAS_FUELS,
                    scale=1e-3,
                ),
                x_column="Year",
                y_column="Value",
                type_column="Name",
                unit="tys. l",
                x_label="Rok",
                y_label="Zużycie paliwa, tys. l",
            ),
        },
    ]
    emission_data = AreaPlotComponent.generate(
        input_data=ExcelDataComponent.load(
            input_file=input_dir / "emissions/emissions.xlsx",
            index_shift=datetime.now().year,
            scale=1e-3,
        ),
        x_column="Year",
        y_column="Value",
        type_column="Name",
        unit="tys. T",
        x_label="Rok",
        y_label="Emisje, tys. T",
    )
    cost_data = BarPlotComponent.generate(
        input_data=ExcelDataComponent.load(
            input_file=input_dir / "total_cost/separate/Total system costs.xlsx",
            index_shift=datetime.now().year,
        ),
        x_column="Year",
        y_column="Value",
        type_column="Name",
        unit="mld PLN",
        x_label="Rok",
        y_label="Koszty, mld PLN",
    )
    hourly_generation_data = [
        {
            "title": BaseComponent.get_translation(energy_type.stem),
            "years": {
                year.stem.replace("gen_", ""): AreaPlotComponent.generate(
                    input_data=ExcelDataComponent.load(
                        input_file=year,
                        index_col="Hour",
                    ),
                    x_column="Hour",
                    y_column="Value",
                    type_column="Name",
                    unit="MWh",
                    x_label="Godzina",
                    y_label="Generacja, MWh",
                )
                for year in energy_type.glob("gen_*.xlsx")
            },
        }
        for energy_type in (input_dir / "hourly_plots/aggregated_hourly_summary_plots_no_termo").iterdir()
    ]

    fraction_data = [
        {
            "title": file.stem.replace("_", " "),
            "content": BarPlotComponent.generate(
                input_data=ExcelDataComponent.load(
                    input_file=file,
                    index_shift=datetime.now().year,
                ),
                x_column="Year",
                y_column="Value",
                type_column="Name",
                unit="%",
                x_label="Rok",
                y_label="Udział, %",
            ),
        }
        for file in (input_dir / "fraction").glob("*_fraction.xlsx")
    ]

    ens_data = TableComponent.generate(
        input_data=ExcelDataComponent.load(
            input_file=input_dir / "ens_plot/ens.xlsx",
            index_col="Network element name",
        )
        .sort_values("Value", ascending=False)
        .rename(
            columns={
                "Network element name": "Nazwa elementu sieci",
                "Name": "Rok",
                "Value": "Energia niedostarczona, MWh",
            }
        )
    )

    return {
        "yearly_demand_data": yearly_demand_data,
        "installed_capacity_data": installed_capacity_data,
        "yearly_generation_data": yearly_generation_data,
        "fuel_consumption_data": fuel_consumption_data,
        "emission_data": emission_data,
        "cost_data": cost_data,
        "hourly_generation_data": hourly_generation_data,
        "fraction_data": fraction_data,
        "ens_data": ens_data,
    }
