import logging

from picamera2 import Picamera2

import resources.core as core

logger = logging.getLogger(__name__)


class Camera:
    def __init__(self, start_frame=0, size=(1920, 1080), movie_info=None):
        self.picam2 = Picamera2()
        self.size = size
        self.frame_number = start_frame
        self.movie_info = movie_info

        self._configure_camera()

    def _configure_camera(self):
        config = self.picam2.create_preview_configuration(
            main={"format": "RGB888", "size": self.size},
            buffer_count=2
        )
        self.picam2.configure(config)
        self.picam2.start()

    def get_frame(self):
        try:
            return self.picam2.capture_array("main")
        except Exception as e:
            logger.error(f"Camera error while getting frame: {e}")
            return None

    def capture_photo(self):
        try:
            self.frame_number += 1
            filename = (
                f"{core.config.frames.export_directory}/frame_"
                f"{self.frame_number:04d}.jpg"
            )
            self.picam2.capture_file(filename, format="jpeg")
            logger.info(f"Frame saved: {filename}")

            if self.movie_info:
                self.movie_info.update()

            return filename

        except Exception as e:
            logger.error(f"Camera error while capturing photo: {e}")

    def stop(self):
        try:
            self.picam2.stop()
        except Exception as e:
            logger.error(f"Camera error while stopping: {e}")

    def set_movie_info(self, movie_info):
        self.movie_info = movie_info
