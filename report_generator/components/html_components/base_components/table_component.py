import pandas as pd

from report_generator.base_component import BaseComponent


class TableComponent(BaseComponent):
    """
    TableComponent.

    A class that represents a table component for rendering DataFrame as HTML.
    """

    @classmethod
    def generate(
        cls,
        input_data: pd.DataFrame,
    ) -> str:
        """
        Generate a bar plot component based on the provided DataFrame and parameters.

        Args:
            input_data (pd.DataFrame): DataFrame containing the data to be converted into a html table.

        Returns:
            dict[str, Any]: Dictionary representing the bar plot component.

        """
        res = f"""
        <table class="table">
          <thead>
            <tr>
              {"".join(f"<th>{col}</th>" for col in input_data.columns)}
            </tr>
          </thead>
          <tbody>
        """
        for _, row in input_data.iterrows():
            res += "<tr>"
            for col in input_data.columns:
                value = row[col]
                res += f"<td>{value}</td>"
            res += "</tr>"

        res += """
          </tbody>
        </table>
        """

        return res
