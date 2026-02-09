import re

import resources.core as core
from utils.logger import setup_logger

logger = setup_logger(__name__)


def check_frames():
    directory = core.config.frames.export_directory
    directory.mkdir(parents=True, exist_ok=True)
    return len(list(directory.glob("frame_*.jpg")))


def count_frames():
    directory = core.config.frames.export_directory
    return len(list(directory.glob("frame_*.jpg")))


def delete_files():
    directory = core.config.frames.export_directory
    if directory.exists() and directory.is_dir():
        for file in directory.iterdir():
            if file.is_file():
                file.unlink()
                logger.info(f"Deleted file: {file}")
            elif file.is_dir():
                logger.warning(f"Skipped folder: {file}")
    return 0


def delete_last_frame():
    directory = core.config.frames.export_directory
    try:
        files = [f for f in directory.iterdir() if f.is_file()]
        if not files:
            return False
        files = sorted(files)
        last_file = files[-1]
        last_file.unlink()
        return True

    except OSError as e:
        logger.error(f"Failed to delete last frame: {e}")
        return False


def get_last_frame_number():
    directory = core.config.frames.export_directory
    if not directory.exists():
        logger.info("Frames directory is empty, no action needed")
        return 0

    max_frame = 0
    pattern = re.compile(r"frame_(\d+)\.jpg")
    for file in directory.iterdir():
        match = pattern.match(file.name)
        if match:
            num = int(match.group(1))
            if num > max_frame:
                max_frame = num
    logger.info(f"Found {max_frame} as the highest frame number in {directory}")
    return max_frame
