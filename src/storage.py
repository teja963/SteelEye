import pandas as pd
import os
import logging
import fsspec

logger = logging.getLogger(__name__)


class Storage:
    """
    Handles file storage and cloud upload.
    """

    def save_csv(self, df: pd.DataFrame, file_path: str):
        """
        Save DataFrame to CSV (append mode).

        :param df: DataFrame to save
        :param file_path: Output file path
        """
        write_header = not os.path.exists(file_path)

        df.to_csv(
            file_path,
            mode="a",
            index=False,
            header=write_header
        )

        logger.info(f"Saved {len(df)} records to {file_path}")

    def upload(self, local_path: str, remote_path: str = "file://output.csv"):
        """
        Upload file using fsspec (cloud-agnostic).

        :param local_path: Local file path
        :param remote_path: Destination path (S3, Azure, local)
        """
        try:
            fs, _, _ = fsspec.get_fs_token_paths(remote_path)
            fs.put(local_path, remote_path)

            logger.info(f"Uploaded {local_path} → {remote_path}")

        except Exception as e:
            logger.warning(f"Upload failed (mock acceptable): {e}")