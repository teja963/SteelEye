from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

DATA_DIR = BASE_DIR / "data"
OUTPUT_FILE = BASE_DIR / "output.csv"

XML_NAMESPACE = {
    "ns": "urn:iso:std:iso:20022:tech:xsd:auth.036.001.02"
}

CHUNK_SIZE = 10000