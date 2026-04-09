import pytest
from SteelEye.src.parser import StreamXMLParser


TEST_FILE = "data/DLTINS_20210117_01of01.xml"


def test_parser_returns_records():
    parser = StreamXMLParser()
    records = list(parser.parse(TEST_FILE))

    assert len(records) > 0


def test_parser_required_fields():
    parser = StreamXMLParser()
    record = next(parser.parse(TEST_FILE))

    required_fields = [
        "FinInstrmGnlAttrbts.Id",
        "FinInstrmGnlAttrbts.FullNm",
        "FinInstrmGnlAttrbts.ClssfctnTp",
        "FinInstrmGnlAttrbts.CmmdtyDerivInd",
        "FinInstrmGnlAttrbts.NtnlCcy",
        "Issr",
    ]

    for field in required_fields:
        assert field in record


def test_parser_no_empty_ids():
    parser = StreamXMLParser()

    for record in parser.parse(TEST_FILE):
        assert record["FinInstrmGnlAttrbts.Id"] != ""