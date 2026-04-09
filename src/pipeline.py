import pandas as pd
import logging
from typing import List
from SteelEye.src.parser import StreamXMLParser
from SteelEye.src.transformer import DataTransformer
from SteelEye.src.storage import Storage
from SteelEye.src.config import CHUNK_SIZE, OUTPUT_FILE

logger = logging.getLogger(__name__)


class DataPipeline:
    """
    End-to-end data processing pipeline.
    """

    def __init__(self):
        self.parser = StreamXMLParser()
        self.transformer = DataTransformer()
        self.storage = Storage()

    def process_file(self, file_path: str):
        logger.info(f"Processing file: {file_path}")

        chunk = []

        for record in self.parser.parse(file_path):
            chunk.append(record)

            if len(chunk) >= CHUNK_SIZE:
                self._process_chunk(chunk)
                chunk.clear()

        if chunk:
            self._process_chunk(chunk)

    def _process_chunk(self, chunk: List[dict]):
        df = pd.DataFrame(chunk)
        df = self.transformer.transform(df)
        self.storage.save_csv(df, OUTPUT_FILE)

    def run(self, file_paths: List[str]):
        for file_path in file_paths:
            self.process_file(file_path)

        self.storage.upload(str(OUTPUT_FILE), "file://output.csv")