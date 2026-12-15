from datetime import datetime
from pathlib import Path
from typing import Any

import pandas as pd

from report_generator.components.dataframe_components.excel_data_component import ExcelDataComponent
from report_generator.components.html_components.base_components.area_plot_component import AreaPlotComponent
from report_generator.components.html_components.base_components.bar_plot_component import BarPlotComponent
from report_generator.components.html_components.base_components.line_plot_component import LinePlotComponent
from report_generator.components.html_components.base_components.pie_plot_component import PiePlotComponent

from .__config import CITY_NAME, GAS_FUELS, LIQUID_FUELS, SCENARIO_NAME, SCENARIO_SHORT_NAME, SOLID_FUELS, BaseComponent
from .utils import extract_gurobi_metrics

__all__ = ["BaseComponent"]


def build_component(input_dir: Path) -> dict[str, Any]:
    """
    Build the context for the report generation by extracting data from various sources and generating plots.

    Args:
        input_dir (Path): The input directory containing scenario data.

    Returns:
        dict[str, Any]: A dictionary containing the context for the report generation.

    """
    res = {
        "optimization": extract_gurobi_metrics(input_dir / "output" / "opt_logs.log"),
        "ee_outer": {},
        "ee_inner": {},
        "heat_outer": {},
        "heat_inner": {},
        "cold_inner": {},
        "heat_inner_v": {},
        "costs": {},
        "fractions": {},
        "fuels": {},
        "emissions": {},
        "params": {
            "scenario_name": SCENARIO_NAME,
            "city_name": CITY_NAME,
            "scenario_short_name": SCENARIO_SHORT_NAME,
        },
    }

    input_dir = input_dir / "plots" / SCENARIO_NAME

    if res["optimization"] is not None:
        convergence_df = pd.DataFrame(res["optimization"]["convergence_history"])
        convergence_df = convergence_df.melt(
            id_vars=["iter"], value_vars=["primal", "dual"], var_name="Type", value_name="Value"
        )

        res["optimization"]["convergence"] = LinePlotComponent.generate(
            input_data=convergence_df,
            x_column="iter",
            y_column="Value",
            type_column="Type",
            unit="",
            x_label="Iteracja",
            y_label="Wartość",
            legend_position="top_right",
            height=500,
        )

        presolve_stats_df = pd.DataFrame(
            {
                "Metric": [
                    "niezerowe elementy (persolv)",
                    "wiersze (persolv)",
                    "wiersze",
                    "kolumny (persolv)",
                    "kolumny",
                ],
                "Value": [
                    res["optimization"].get("presolved_nonzeros", 0),
                    res["optimization"].get("presolved_rows", 0),
                    res["optimization"].get("rows_original", 0),
                    res["optimization"].get("presolved_cols", 0),
                    res["optimization"].get("cols_original", 0),
                ],
            }
        )

        res["optimization"]["presolve_stats"] = BarPlotComponent.generate(
            input_data=presolve_stats_df,
            x_column="Metric",
            y_column="Value",
            type_column="Metric",
            unit="",
            x_label="Metryka",
            y_label="Wartość",
            height=300,
            legend_position="hidden",
        )

    for file in (input_dir / "generation" / "aggregated_generation").glob("gen_*.xlsx"):
        ee_type = file.stem.removeprefix("gen_").lower()
        res[ee_type]["generation"] = AreaPlotComponent.generate(
            input_data=ExcelDataComponent.load(
                input_file=file,
                index_shift=datetime.now().year,
            ),
            x_column="Year",
            y_column="Value",
            type_column="Name",
            unit="GWh",
            x_label="Rok",
            y_label="Generacja, GWh",
            legend_position="top_right",
        )

    for file in (input_dir / "installed_capacity").glob("agg_*.xlsx"):
        ee_type = file.stem.removeprefix("agg_").removesuffix("_installed_capacity").lower()
        res[ee_type]["installed_capacity"] = BarPlotComponent.generate(
            input_data=ExcelDataComponent.load(
                input_file=file,
                index_shift=datetime.now().year,
            ),
            x_column="Year",
            y_column="Value",
            type_column="Name",
            unit="MW",
            x_label="Rok",
            y_label="Zainstalowana moc, MW",
            legend_position="top_right",
        )

    for file in (input_dir / "demand").glob("demand_*.xlsx"):
        ee_type = file.stem.removeprefix("demand_").lower()
        res[ee_type]["demand"] = AreaPlotComponent.generate(
            input_data=ExcelDataComponent.load(
                input_file=file,
                index_shift=datetime.now().year,
                scale=1e-3,
            ),
            x_column="Year",
            y_column="Value",
            type_column="Name",
            unit="GWh",
            x_label="Rok",
            y_label="Zapotrzebowanie, GWh",
            legend_position="top_right",
        )

    res["fuels"]["solid_fuels"] = AreaPlotComponent.generate(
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
        legend_position="top_right",
    )

    res["fuels"]["gas_fuels"] = AreaPlotComponent.generate(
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
        legend_position="top_right",
    )

    res["fuels"]["liquid_fuels"] = AreaPlotComponent.generate(
        input_data=ExcelDataComponent.load(
            input_file=input_dir / "fuel/fuel_usage.xlsx",
            index_shift=datetime.now().year,
            exclude_columns=SOLID_FUELS + GAS_FUELS,
        ),
        x_column="Year",
        y_column="Value",
        type_column="Name",
        unit="tys. l",
        x_label="Rok",
        y_label="Zużycie paliwa, T",
        legend_position="top_right",
    )

    res["emissions"]["yearly_emissions"] = LinePlotComponent.generate(
        input_data=ExcelDataComponent.load(
            input_file=input_dir / "emissions/emissions.xlsx",
            index_shift=datetime.now().year,
            scale=1e-3,
        )
        .loc[lambda df: df["Name"] == "CO2"]
        .sort_index(),
        x_column="Year",
        y_column="Value",
        type_column="Name",
        unit="tys. T",
        x_label="Rok",
        y_label="Emisje, tys. T",
        legend_position="hidden",
    )

    costs_df = ExcelDataComponent.load(
        input_file=input_dir / "total_cost" / "cumulative" / "Total system costs.xlsx",
        index_shift=datetime.now().year,
    )
    costs_df = costs_df.loc[costs_df.Year == costs_df.Year.max()]
    costs_df["level2"] = "Suma kosztów"
    res["costs"]["total_costs"] = PiePlotComponent.generate(
        input_data=costs_df.loc[costs_df.Year == costs_df.Year.max()],
        x_column=["level2", "Name"],
        y_column="Value",
        type_column="Name",
        unit="mld zł",
        height=250,
    )

    costs_df = ExcelDataComponent.load(
        input_file=input_dir / "total_cost" / "separate" / "Total system costs.xlsx",
        index_shift=datetime.now().year,
    )
    res["costs"]["yearly_costs"] = BarPlotComponent.generate(
        input_data=costs_df,
        x_column="Year",
        y_column="Value",
        type_column="Name",
        unit="mld zł/rok",
        x_label="Rok",
        y_label="Roczne koszty, mld zł/rok",
        legend_position="top_right",
    )

    costs_df = ExcelDataComponent.load(
        input_file=input_dir / "total_cost_no_ens" / "separate" / "Separate costs.xlsx",
        index_shift=datetime.now().year,
    )

    res["costs"]["technology_costs"] = BarPlotComponent.generate(
        input_data=costs_df,
        x_column="Year",
        y_column="Value",
        type_column="Name",
        unit="mld zł/rok",
        x_label="Rok",
        y_label="Roczne koszty, mld zł/rok",
        legend_position="top_right",
        height=800,
    )

    tmp = {}
    for file in (input_dir / "fraction").glob("*_fraction.xlsx"):
        building_type = file.stem.removesuffix("_fractions").split("_")[0]
        if building_type in tmp:
            tmp[building_type]["count"] += 1
            tmp[building_type]["data"] = pd.concat(
                [
                    tmp[building_type]["data"],
                    ExcelDataComponent.load(
                        input_file=file,
                        index_shift=datetime.now().year,
                    ),
                ]
            )
        else:
            tmp[building_type] = {
                "count": 1,
                "data": ExcelDataComponent.load(
                    input_file=file,
                    index_shift=datetime.now().year,
                ),
            }

    for building_type, data in tmp.items():
        data = data["data"]
        data["Name"] = data["Name"].apply(lambda x: BaseComponent.get_translation(x.split("__")[1]))
        data = data.groupby(["Name", "Year"], as_index=False).sum()
        data["Value"] /= tmp[building_type]["count"] / 100

        res["fractions"][building_type] = BarPlotComponent.generate(
            input_data=data,
            x_column="Year",
            y_column="Value",
            type_column="Name",
            unit="%",
            x_label="Rok",
            y_label=f"Udział budynków {building_type}, %",
            legend_position="top_right",
        )

    for dir in (input_dir / "hourly_plots" / "aggregated_hourly_summary_plots").iterdir():
        ee_type = dir.stem.lower()
        first_year = 3000
        last_year = 2000
        for file in dir.glob("gen_*.xlsx"):
            year = int(file.stem.removeprefix("gen_"))
            if year < first_year:
                first_year = year
            if year > last_year:
                last_year = year

        data = ExcelDataComponent.load(
            input_file=dir / f"gen_{first_year}.xlsx",
            index_col="Hour",
        )

        hour_binding = {}
        for i, hour in enumerate(sorted(data["Hour"].unique())):
            hour_binding[hour] = i

        data["Hour"] = data["Hour"].map(hour_binding)

        res[ee_type]["first_year"] = AreaPlotComponent.generate(
            input_data=data,
            x_column="Hour",
            y_column="Value",
            type_column="Name",
            unit="MWh",
            x_label="Godzina",
            y_label=f"Generacja w roku {datetime.now().year}, MWh",
            legend_position="top_right",
        )

        data = ExcelDataComponent.load(
            input_file=dir / f"gen_{last_year}.xlsx",
            index_col="Hour",
        )

        hour_binding = {}
        for i, hour in enumerate(sorted(data["Hour"].unique())):
            hour_binding[hour] = i

        data["Hour"] = data["Hour"].map(hour_binding)

        res[ee_type]["last_year"] = AreaPlotComponent.generate(
            input_data=data,
            x_column="Hour",
            y_column="Value",
            type_column="Name",
            unit="MWh",
            x_label="Godzina",
            y_label=f"Generacja w roku {datetime.now().year - first_year - last_year}, MWh",
            legend_position="top_right",
        )

    return res
