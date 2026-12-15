import logging
from pathlib import Path

import pandas as pd

from report_generator.base_component import BaseComponent

logger = logging.getLogger(__name__)


class ExcelDataComponent(BaseComponent):
    """
    ExcelDataComponent.

    A class that represents a component for loading data from an Excel file into a DataFrame.
    This component provides functionality to load data, exclude specified columns, and apply transformations
    such as scaling and index shifting.
    It also includes methods for reordering columns and translating names based on a predefined mapping.
    """

    @classmethod
    def load(
        cls,
        input_file: Path | str,
        exclude_columns: list[str] | None = None,
        sheet_name: str = 0,
        index_col: str = "Year",
        index_shift: int = 0,
        scale: float = 1.0,
    ) -> pd.DataFrame:
        """
        Load data from an Excel file into a DataFrame, excluding specified columns.

        Args:
            input_file (Path | str): Path to the Excel file.
            exclude_columns (list[str], optional): List of columns to exclude from the DataFrame. Defaults to None.
            sheet_name (str, optional): Name of the sheet to load. Defaults to None, which loads the first sheet.
            index_col (str, optional): Index column name. Defaults to "Year".
            index_shift (int, optional): Value to add to the index column. Defaults to 0.
            scale (float, optional): Scale factor to apply to the 'Value' column. Defaults

        Returns:
            pd.DataFrame: DataFrame containing the loaded data, with specified columns excluded.

        """
        df = pd.read_excel(input_file, sheet_name=sheet_name)
        if exclude_columns:
            df = df.drop(columns=exclude_columns, errors="ignore")

        df = df[cls.reorder(df.columns)]
        df = df.loc[:, (df != 0).any(axis=0)]
        df = df.set_index(index_col).stack().reset_index()
        df.rename(columns={"level_1": "Name", 0: "Value"}, inplace=True)
        df["Name"] = df["Name"].apply(lambda x: cls.get_translation(x))
        order = df["Name"].unique().tolist()
        df = df.groupby([index_col, "Name"], as_index=False).sum()

        df.sort_values(
            by="Name",
            inplace=True,
            key=lambda x: x.apply(lambda x: order.index(x) if x in order else len(order)),
        )

        if index_shift != 0:
            df[index_col] += index_shift

        if scale != 1.0:
            df["Value"] *= scale

        logger.info(f"Loaded {len(df)} rows from {input_file}")

        return df
