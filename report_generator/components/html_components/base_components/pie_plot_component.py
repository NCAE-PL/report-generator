import pandas as pd
import plotly.express as px

from report_generator.base_component import BaseComponent
from report_generator.components.html_components.base_components.utils import get_plotly_legend_config


class PiePlotComponent(BaseComponent):
    """
    PiePlotComponent.

    Generuje wykres kołowy lub sunburst (gdy x_column to lista) i zwraca HTML.
    """

    @classmethod
    def generate(
        cls,
        input_data: pd.DataFrame,
        x_column: str | list[str],
        y_column: str,
        type_column: str | None = None,
        unit: str = "",
        title: str | None = None,
        legend_position: str = "right",
        height: int = 400,
    ) -> str:
        """
        Generate a pie or sunburst plot component based on the provided DataFrame and parameters.

        Args:
            input_data (pd.DataFrame): DataFrame containing the data to be plotted.
            x_column (str | list[str]): Column name(s) for the hierarchical levels (for sunburst).
            y_column (str): Column name for the values.
            type_column (str, optional): Column name for the type of data. Defaults to None.
            unit (str, optional): Unit of measurement for the values. Defaults to "".
            title (str, optional): Title of the plot. Defaults to None.
            legend_position (str, optional): Position of the legend
                ("top_right", "top_left", "right"). Defaults to "right".
            height (int, optional): Height of the plot in pixels. Defaults to 400.

        Returns:
            str: HTML representation of the pie or sunburst plot.

        """
        input_data = input_data.copy()
        color_palette = {cls.get_translation(key): value for key, value in cls.COLOR_MAP.items()}

        fig = px.sunburst(
            input_data,
            path=x_column if isinstance(x_column, list) else [x_column],
            values=y_column,
            color=type_column if type_column is not None else None,
            color_discrete_map=color_palette if type_column is not None else None,
            custom_data=type_column if type_column is not None else None,
        )
        fig.update_traces(
            hovertemplate=f"%{{label}}: <b>%{{value:.2f}}</b> {unit}<extra></extra>",
            leaf=dict(opacity=1),
        )

        fig.update_layout(
            title=title,
            template="plotly_white",
            legend=get_plotly_legend_config(legend_position) | {"itemsizing": "constant"},
            margin=dict(l=20, r=20, t=20, b=20),
            height=height,
            font=BaseComponent.PLOTLY_FONT,
        )

        if cls.ADDITIONAL_PLOTLY_LAYOUT_CONFIG:
            fig.update_layout(**cls.ADDITIONAL_PLOTLY_LAYOUT_CONFIG)

        return fig.to_html(
            full_html=False,
            include_plotlyjs=cls.PLOTLY_JS,
            config={
                "responsive": True,
                "displayModeBar": True,
                "displaylogo": False,
                "modeBarButtonsToRemove": [
                    "zoom",
                    "pan",
                    "select",
                    "zoomIn",
                    "zoomOut",
                    "autoScale",
                    "resetScale",
                    "lasso2d",
                    "toImage",
                ],
            },
        )
