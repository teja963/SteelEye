import xml.etree.ElementTree as ET
from typing import Generator, Dict
import logging
from SteelEye.src.config import XML_NAMESPACE

logger = logging.getLogger(__name__)


class StreamXMLParser:
    """
    Stream-based XML parser for large ESMA files.

    This parser uses iterparse to efficiently process large XML files
    without loading them entirely into memory. It also filters out
    incomplete or invalid records.
    """

    def parse(self, file_path: str) -> Generator[Dict, None, None]:
        """
        Stream parse XML file and yield valid records.

        :param file_path: Path to XML file
        :yield: Dictionary containing extracted fields
        """
        context = ET.iterparse(file_path, events=("end",))

        for _, elem in context:
            if elem.tag.endswith("FinInstrm"):
                try:
                    termntd = elem.find(".//ns:TermntdRcrd", XML_NAMESPACE)
                    if termntd is None:
                        elem.clear()
                        continue

                    gnl = termntd.find(".//ns:FinInstrmGnlAttrbts", XML_NAMESPACE)
                    if gnl is None:
                        elem.clear()
                        continue

                    record = {
                        "FinInstrmGnlAttrbts.Id": self._get_text(gnl, "ns:Id"),
                        "FinInstrmGnlAttrbts.FullNm": self._get_text(gnl, "ns:FullNm"),
                        "FinInstrmGnlAttrbts.ClssfctnTp": self._get_text(gnl, "ns:ClssfctnTp"),
                        "FinInstrmGnlAttrbts.CmmdtyDerivInd": self._get_text(gnl, "ns:CmmdtyDerivInd"),
                        "FinInstrmGnlAttrbts.NtnlCcy": self._get_text(gnl, "ns:NtnlCcy"),
                        "Issr": self._get_text(termntd, "ns:Issr"),
                    }

                    # Filter invalid rows
                    if not record["FinInstrmGnlAttrbts.Id"]:
                        elem.clear()
                        continue

                    if not record["FinInstrmGnlAttrbts.FullNm"]:
                        elem.clear()
                        continue

                    yield record

                except Exception as e:
                    logger.warning(f"Error parsing record: {e}")

                finally:
                    elem.clear()

    @staticmethod
    def _get_text(parent, tag: str) -> str:
        """
        Safely extract text from XML element.

        :param parent: Parent XML node
        :param tag: Tag name
        :return: Extracted text or empty string
        """
        if parent is None:
            return ""

        el = parent.find(tag, XML_NAMESPACE)
        return el.text.strip() if el is not None and el.text else ""