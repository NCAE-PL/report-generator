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

BaseComponent.TRANSLATIONS = {
    # Visual elements translations
    "Year": "Rok",
    "Installed Capacity": "Zainstalowana moc, GW",
    "Unit Type": "Typ jednostki",
    "Generation": "Generacja, TWh",
    "Fuel Type": "Typ paliwa",
    "Fuel usage": "Zużycie paliwa",
    # Data translations
    "ENS": "Energia niedostarczona",
    "COAL": "Węgiel kamienny",
    "BIOMASS": "Biomasa",
    "GAS": "Gaz",
    "HYDRO": "Woda",
    "HYDRO_PUMP": "Woda (pomp.)",
    "LIGNITE": "Węgiel brunatny",
    "NUCLEAR": "Jądrowa",
    "SUN": "Słoneczna",
    "LOCAL_RES_TO_KSE": "Lokalne źródła do KSE",
    "WIND_ONSHORE": "Wiatr (lądowa)",
    "WIND_OFFSHORE": "Wiatr (morska)",
    "dummy_ENS": "Energia niedostarczona",
    "SHORTTERM_EE_STORAGE": "Magazynowanie energii",
    "EENERGY": "Elektryczne generatory ciepła",
    "KSE": "Krajowy System Energetyczny",
    "SUN_SMALL_SCALE": "Słoneczna (mała skala)",
    "ELECTROLYSER": "Elektrolizer",
    "H2_STORAGE": "Magazynowanie wodoru",
    "LONGTERM_HEAT_STORAGE": "Magazynowanie ciepła (długoterminowe)",
    "OIL": "Ropa naftowa",
    "DISTRICT_HEATING": "System ciepłowniczy",
    "SHORTTERM_HEAT_STORAGE": "Magazynowanie ciepła (krótkoterminowe)",
    "Gaz": "Produkcja gazu",
    "dump": "Energia zmarnowana (dump)",
    "SINGLE_FAMILY": "Mieszkalnictwo",
    "MULTI_FAMILY": "Mieszkalnictwo",
    "OTHER": "Usługi i inne",
    "INDUSTRY": "Przemysł",
    "DATA_CENTERS": "Centra danych",
    "EV_HOME": "Transport",
    "EV_OUT": "Transport",
    # Energy types translations
    "ELECTRICITY_END": "Energia elektryczna w KSE",
    "ELECTRICITY_USABLE": "Energia elektryczna użyteczna",
    "HEAT_END": "Ciepło systemowe",
    "HEAT_USABLE": "Ciepło użytkowe",
    "H2_USABLE": "Wodór",
    "NATURAL_GAS": "Gaz ziemny",
    # Fuel types translations
    "lignite_KSE": "Węgiel brunatny (KSE)",
    "coal_DH": "Węgiel kamienny (Ciepłownictwo)",
    "nuclear_EJ1": "Energia jądrowa (EJ1)",
    "nuclear_EJ2": "Energia jądrowa (EJ2)",
    "biomass_DH": "Biomasa (Ciepłownictwo)",
    "oil_DH": "Ropa naftowa (Ciepłownictwo)",
    "coal_NDH": "Węgiel kamienny (NDH)",
    "oil_NDH": "Ropa naftowa (NDH)",
    "biomass_NDH": "Biomasa (NDH)",
    "gas_DH": "Gaz ziemny (Ciepłownictwo)",
    "gas_NDH": "Gaz ziemny (NDH)",
    "biometan_DH": "Biometan (Ciepłownictwo)",
    # Costs types translations
    "capex": "Koszty inwestycyjne (CAPEX)",
    "opex": "Koszty operacyjne (OPEX)",
    "fuel": "Koszty paliw",
    "emissions": "Koszty emisji",
    "transmission": "Koszty przesyłu",
}

BaseComponent.ORDER = [
    # Unit types
    "ENS",
    "Gaz",
    "SHORTTERM_HEAT_STORAGELONGTERM_HEAT_STORAGE",
    "DISTRICT_HEATING",
    "H2_STORAGE",
    "ELECTROLYSER",
    "SUN_SMALL_SCALEEENERGY",
    "KSE",
    "SHORTTERM_EE_STORAGE",
    "SUN",
    "LOCAL_RES_TO_KSE",
    "WIND_ONSHORE",
    "WIND_OFFSHORE",
    "HYDRO",
    "HYDRO_PUMP",
    "GAS",
    "BIOMASS",
    "OIL",
    "LIGNITE",
    "COAL",
    "NUCLEAR",
    # Fuels
    "biomass_DH",
    "biomass_NDH",
    "oil_DH",
    "oil_NDH",
    "nuclear_EJ1",
    "nuclear_EJ2",
    "lignite_KSE",
    "coal_NDH",
    "coal_DH",
    "biometan_DH",
    "gas_NDH",
    "gas_DH",
    # Costs
    "capex",
    "opex",
    "fuel",
    "emissions",
    "transmission",
]

BaseComponent.COLOR_MAP = {
    # Colors for unit types
    "COAL": "#2E2E2E",
    "LIGNITE": "#8B5A2B",
    "GAS": "#D97742",
    "NUCLEAR": "#F0C808",
    "HYDRO": "#4D85BD",
    "HYDRO_PUMP": "#A2CBEA",
    "WIND_ONSHORE": "#6DA96F",
    "WIND_OFFSHORE": "#4C9FAD",
    "SUN": "#FDBF57",
    "BIOMASS": "#9D814B",
    "dummy_ENS": "#BFBFBF",
    "ENS": "#BFBFBF",
    "LOCAL_RES_TO_KSE": "#BFBFBF",
    "SHORTTERM_EE_STORAGE": "#2cde8b",
    "EENERGY": "#FF6F61",
    "KSE": "#1E90FF",
    "SUN_SMALL_SCALE": "#FDBF57",
    "ELECTROLYSER": "#8A2BE2",
    "H2_STORAGE": "#20B2AA",
    "LONGTERM_HEAT_STORAGE": "#FFD700",
    "OIL": "#A0522D",
    "DISTRICT_HEATING": "#DC143C",
    "SHORTTERM_HEAT_STORAGE": "#4682B4",
    "Gaz": "#228B22",
    "dump": "#B0C4DE",
    # Colors for fuel types
    "lignite_KSE": "#7C4C00",
    "coal_DH": "#333333",
    "coal_NDH": "#444444",
    "nuclear_EJ1": "#FFD700",
    "nuclear_EJ2": "#E6C200",
    "biomass_DH": "#8C6D3F",
    "biomass_NDH": "#A3835F",
    "oil_DH": "#A63E26",
    "oil_NDH": "#B24C32",
    "gas_DH": "#357ABD",
    "gas_NDH": "#4A90E2",
    "biometan_DH": "#50A684",
    # Colors for costs
    "capex": "#4A90E2",
    "opex": "#7ED321",
    "fuel": "#D35400",
    "emissions": "#B03A2E",
    "transmission": "#A569BD",
}

SOLID_FUELS = [
    "lignite_KSE",
    "coal_DH",
    "nuclear_EJ1",
    "nuclear_EJ2",
    "biomass_DH",
    "coal_NDH",
    "biomass_NDH",
]
GAS_FUELS = ["gas_DH", "gas_NDH", "biometan_DH"]
LIQUID_FUELS = ["oil_DH", "oil_NDH"]


def build_component(input_dir: Path) -> dict[str, Any]:
    """
    Build the component for Raport Zefir dla Kraju.

    Returns:
        dict[str, Any]: A dictionary containing the context for the report generation.
        It includes yearly demand data, installed capacity data, yearly generation data,
        fuel consumption data, emission data, and cost data.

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
                    unit="TWh",
                    x_label="Rok",
                    y_label="Zapotrzebowanie, TWh",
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
                unit="GW",
                x_label="Rok",
                y_label="Zainstalowana moc, GW",
            ),
        }
        for file in (input_dir / "installed_capacity").glob("agg_*.xlsx")
    ]

    yearly_generation_data = []

    for file in (input_dir / "generation/aggregated_generation").glob("gen_*.xlsx"):
        df = ExcelDataComponent.load(
            input_file=file,
            index_shift=datetime.now().year,
            exclude_columns=["KSE", "DISTRICT_HEATING"],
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
                    unit="TWh",
                    x_label="Rok",
                    y_label="Generacja, TWh",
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
                unit="mln T",
                x_label="Rok",
                y_label="Zużycie paliwa, mln t",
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
                unit="mld m3",
                x_label="Rok",
                y_label="Zużycie paliwa, mld m3",
            ),
        },
        {
            "title": "Paliwa ciekłe",
            "content": AreaPlotComponent.generate(
                input_data=ExcelDataComponent.load(
                    input_file=input_dir / "fuel/fuel_usage.xlsx",
                    index_shift=datetime.now().year,
                    exclude_columns=SOLID_FUELS + GAS_FUELS,
                ),
                x_column="Year",
                y_column="Value",
                type_column="Name",
                unit="mln l",
                x_label="Rok",
                y_label="Zużycie paliwa, mln l",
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
        type_column=None,
        unit="mln T",
        x_label="Rok",
        y_label="Emisje CO2, mln T",
    )
    cost_data = BarPlotComponent.generate(
        input_data=ExcelDataComponent.load(
            input_file=input_dir / "total_cost/separate/Total system costs.xlsx",
            index_shift=datetime.now().year,
            scale=1e-3,
        ),
        x_column="Year",
        y_column="Value",
        type_column="Name",
        unit="mld PLN",
        x_label="Rok",
        y_label="Koszty, mld PLN",
    )

    return {
        "yearly_demand_data": yearly_demand_data,
        "installed_capacity_data": installed_capacity_data,
        "yearly_generation_data": yearly_generation_data,
        "fuel_consumption_data": fuel_consumption_data,
        "emission_data": emission_data,
        "cost_data": cost_data,
    }
