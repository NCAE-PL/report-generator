import pandas as pd
import plotly.graph_objects as go

from report_generator.base_component import BaseComponent
from report_generator.components.html_components.base_components.utils import get_plotly_legend_config


class BarPlotComponent(BaseComponent):
    """
    BarPlotComponent.

    A class that represents a bar plot component for rendering DataFrame as HTML using Plotly.
    """

    @classmethod
    def generate(
        cls,
        input_data: pd.DataFrame,
        x_column: str | list[str],
        y_column: str,
        type_column: str | None = None,
        unit: str = "",
        x_label: str | None = None,
        y_label: str | None = None,
        title: str | None = None,
        legend_position: str = "right",
        height: int = 400,
    ) -> str:
        """
        Generate a bar plot component based on the provided DataFrame and parameters.

        Args:
            input_data (pd.DataFrame): DataFrame containing the data to be plotted.
            x_column (str): Column name for the x-axis.
            y_column (str): Column name for the y-axis.
            type_column (str): Column name for the type of data.
            unit (str, optional): Unit of measurement for the y-axis. Defaults to "".
            x_label (str, optional): Custom label for the x-axis. Defaults to None.
            y_label (str, optional): Custom label for the y-axis. Defaults to None.
            title (str, optional): Title of the plot. Defaults to None.
            legend_position (str, optional): Position of the legend
                ("top_right", "top_left", "right"). Defaults to "top_right".
            height (int, optional): Height of the plot in pixels. Defaults to 400.

        Returns:
            dict[str, Any]: Dictionary representing the bar plot component.

        """
        input_data = input_data[::-1]
        color_palette = {cls.get_translation(key): value for key, value in cls.COLOR_MAP.items()}

        fig = go.Figure()

        if type_column is not None:
            for type_value in input_data[type_column].unique():
                subset = input_data[(input_data[type_column] == type_value)].copy()
                subset.sort_values(x_column, inplace=True)

                fig.add_bar(
                    x=[subset[x] for x in x_column] if isinstance(x_column, list) else subset[x_column],
                    y=subset[y_column],
                    name=type_value,
                    hovertemplate=f"{type_value}: <b>%{{y:.2f}}</b> {unit}<extra></extra>",
                    marker_color=color_palette.get(type_value),
                )
        else:
            subset = input_data.sort_values(x_column)

            fig.add_bar(
                x=[subset[x] for x in x_column] if isinstance(x_column, list) else subset[x_column],
                y=subset[y_column],
                hovertemplate=f"<b>%{{y:.2f}}</b> {unit}<extra></extra>",
            )

        fig.update_layout(
            barmode="stack",
            title=title,
            xaxis_title=x_label,
            yaxis_title=y_label,
            template="plotly_white",
            legend=get_plotly_legend_config(
                legend_position,
                legend_config=dict(
                    itemsizing="constant",
                    traceorder="reversed",
                ),
            ),
            margin=dict(l=20, r=20, t=20, b=20) if title is None else dict(l=20, r=20, t=40, b=20),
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
