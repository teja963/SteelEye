import pandas as pd


class DataTransformer:
    """
    Handles transformation logic for financial instrument data.
    """

    def transform(self, df: pd.DataFrame) -> pd.DataFrame:
        """
        Add computed columns to DataFrame.

        :param df: Input DataFrame
        :return: Transformed DataFrame
        """
        df["FinInstrmGnlAttrbts.FullNm"] = df[
            "FinInstrmGnlAttrbts.FullNm"
        ].fillna("")

        df["a_count"] = df["FinInstrmGnlAttrbts.FullNm"].str.count("a")

        df["contains_a"] = df["a_count"].apply(
            lambda x: "YES" if x > 0 else "NO"
        )

        return df