from datetime import datetime
from pathlib import Path
from typing import Any

from report_generator.components.dataframe_components.excel_data_component import ExcelDataComponent
from report_generator.components.html_components.base_components.area_plot_component import AreaPlotComponent

from ..__config import BaseComponent

__all__ = ["BaseComponent"]


def build_component(input_dir: Path) -> dict[str, Any]:
    """
    Build the component for the generation plots in the ZdP scenarios comparison report.

    Args:
        input_dir (Path): The input directory containing scenario data.

    Returns:
        dict[str, Any]: A dictionary containing the context for the report generation.
        It includes generation data visualizations.

    """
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
                    legend_position="top_right",
                ),
            }
        )
    return {"yearly_generation": yearly_generation_data}
