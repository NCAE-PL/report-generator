import pandas as pd
import plotly.express as px

from report_generator.base_component import BaseComponent
from report_generator.components.html_components.base_components.utils import get_plotly_legend_config


class AreaPlotComponent(BaseComponent):
    """
    AreaPlotComponent.

    A class that represents an area plot component for rendering DataFrame as HTML using Plotly.
    This component generates an area plot with customizable x and y axes, type differentiation, and unit
    representation.
    """

    @classmethod
    def generate(
        cls,
        input_data: pd.DataFrame,
        x_column: str,
        y_column: str,
        type_column: str | None = None,
        unit: str = "",
        x_label: str | None = None,
        y_label: str | None = None,
        title: str = None,
        legend_position: str = "right",
        height: int = 400,
    ) -> str:
        """
        Generate bar plot component based on the provided DataFrame and parameters.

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

        fig = px.area(
            data_frame=input_data,
            x=x_column,
            y=y_column,
            color=type_column,
            color_discrete_map={cls.get_translation(key): value for key, value in cls.COLOR_MAP.items()},
            custom_data=type_column,
        )
        fig.update_traces(
            hovertemplate="<b>%{y:.2f}</b> " + unit,
            line=dict(width=0),
        )
        for trace in fig.data:
            color = trace.line.color
            trace.update(fillcolor=color, opacity=1.0)

        fig.update_layout(
            xaxis_title=x_label,
            yaxis_title=y_label,
            legend_title=None,
            title=title,
            hovermode="x unified",
            template="plotly_white",
            margin=dict(l=20, r=20, t=20, b=20) if title is None else dict(l=20, r=20, t=40, b=20),
            legend=get_plotly_legend_config(legend_position),
            legend_traceorder="reversed",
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
