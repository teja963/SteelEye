import os
import pandas as pd
from SteelEye.src.pipeline import DataPipeline
from SteelEye.src.config import OUTPUT_FILE


TEST_FILE = "data/DLTINS_20210117_01of01.xml"


def test_pipeline_creates_output():
    # Remove old file if exists
    if os.path.exists(OUTPUT_FILE):
        os.remove(OUTPUT_FILE)

    pipeline = DataPipeline()
    pipeline.run([TEST_FILE])

    assert os.path.exists(OUTPUT_FILE)


def test_pipeline_output_content():
    pipeline = DataPipeline()
    pipeline.run([TEST_FILE])

    df = pd.read_csv(OUTPUT_FILE)

    assert len(df) > 0
    assert "Issr" in df.columns
    assert "a_count" in df.columns
    assert "contains_a" in df.columns


def test_pipeline_no_empty_rows():
    pipeline = DataPipeline()
    pipeline.run([TEST_FILE])

    df = pd.read_csv(OUTPUT_FILE)

    assert df["FinInstrmGnlAttrbts.Id"].isnull().sum() == 0
    assert (df["FinInstrmGnlAttrbts.Id"] == "").sum() == 0