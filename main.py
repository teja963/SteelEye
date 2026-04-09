import logging
from pathlib import Path
from SteelEye.src.pipeline import DataPipeline
from SteelEye.src.config import DATA_DIR

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

logger = logging.getLogger(__name__)


def main():
    pipeline = DataPipeline()

    xml_files = list(Path(DATA_DIR).glob("*.xml"))
    logger.info(f"Processing {len(xml_files)} XML files")

    pipeline.run(xml_files)


if __name__ == "__main__":
    main()