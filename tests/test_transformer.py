import pandas as pd
from SteelEye.src.transformer import DataTransformer


def test_transform_basic():
    df = pd.DataFrame({
        "FinInstrmGnlAttrbts.FullNm": ["apple", "sky", None]
    })

    transformer = DataTransformer()
    result = transformer.transform(df)

    assert result["a_count"].tolist() == [1, 0, 0]
    assert result["contains_a"].tolist() == ["YES", "NO", "NO"]


def test_transform_columns_exist():
    df = pd.DataFrame({
        "FinInstrmGnlAttrbts.FullNm": ["abc"]
    })

    transformer = DataTransformer()
    result = transformer.transform(df)

    assert "a_count" in result.columns
    assert "contains_a" in result.columns