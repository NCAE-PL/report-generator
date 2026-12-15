def get_plotly_legend_config(legend_position: str, legend_config: dict | None = None) -> dict:
    """
    Return a Plotly legend configuration dictionary based on the specified position.

    Args:
        legend_position (str): Position of the legend. Options are "top_right", "top_left", "hidden" or right.
        legend_config (dict): Additional legend configuration options to merge.

    Returns:
        dict: Plotly legend configuration.

    """
    if legend_position == "top_right":
        legend = dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1)
    elif legend_position == "top_left":
        legend = dict(orientation="h", yanchor="bottom", y=1.02, xanchor="left", x=0)
    elif legend_position == "hidden":
        return {"visible": False}
    else:
        legend = {}

    return legend | legend_config if legend_config else legend
