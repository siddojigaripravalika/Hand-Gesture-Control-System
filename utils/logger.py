"""
=========================================================
Hand Gesture Control System
---------------------------------------------------------
Logging Utility

Author : Pravalika
=========================================================
"""

import logging
import os

from utils.helper import Helper


class Logger:
    """
    Handles application logging.
    """

    def __init__(self):

        # Create logs folder if needed
        Helper.create_folder("logs")

        self.logger = logging.getLogger(
            "AIHandGestureVolumeControl"
        )

        self.logger.setLevel(logging.INFO)

        log_file = os.path.join(
            "logs",
            "application.log"
        )

        file_handler = logging.FileHandler(
            log_file
        )

        formatter = logging.Formatter(
            "%(asctime)s | %(levelname)s | %(message)s"
        )

        file_handler.setFormatter(
            formatter
        )

        if not self.logger.handlers:
            self.logger.addHandler(
                file_handler
            )
    def info(self, message):
        """
        Log an informational message.

        Example:
            Camera Started
            Hand Detected
        """

        self.logger.info(message)


    def warning(self, message):
        """
        Log a warning message.

        Example:
            Hand Lost
            Low FPS
        """

        self.logger.warning(message)


    def error(self, message):
        """
        Log an error message.

        Example:
            Camera Failed
            Volume Control Error
        """

        self.logger.error(message)


    def exception(self, message):
        """
        Log an exception with traceback.

        Example:
            Unexpected Runtime Error
        """

        self.logger.exception(message)
    def application_started(self):
        """
        Log application startup.
        """

        self.info("=" * 60)
        self.info("Application Started")
        self.info("=" * 60)


    def application_closed(self):
        """
        Log application shutdown.
        """

        self.info("=" * 60)
        self.info("Application Closed")
        self.info("=" * 60)


    def camera_started(self):
        """
        Log camera startup.
        """

        self.info("Camera Started")


    def camera_closed(self):
        """
        Log camera shutdown.
        """

        self.info("Camera Closed")
        