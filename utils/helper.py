"""
=========================================================
Hand Gesture Control System
---------------------------------------------------------
General Helper Functions

Author : Pravalika
=========================================================
"""

import math
import os
from datetime import datetime

import numpy as np


class Helper:
    """
    General helper functions used throughout
    the project.
    """
    # Math Functions
    @staticmethod
    def calculate_distance(x1, y1, x2, y2):
        """
        Calculate Euclidean distance between two points.
        """

        return math.hypot(x2 - x1, y2 - y1)

    @staticmethod
    def clamp(value, minimum, maximum):
        """
        Keep a value inside a given range.
        """

        return max(minimum, min(value, maximum))

    @staticmethod
    def distance_to_volume(
        distance,
        min_distance,
        max_distance,
        min_volume,
        max_volume
    ):
        """
        Convert finger distance to Windows volume.
        """

        return np.interp(
            distance,
            [min_distance, max_distance],
            [min_volume, max_volume]
        )

    @staticmethod
    def distance_to_percentage(
        distance,
        min_distance,
        max_distance
    ):
        """
        Convert finger distance to volume percentage.
        """

        return np.interp(
            distance,
            [min_distance, max_distance],
            [0, 100]
        )

    @staticmethod
    def distance_to_bar(
        distance,
        min_distance,
        max_distance
    ):
        """
        Convert finger distance to UI bar height.
        """

        return np.interp(
            distance,
            [min_distance, max_distance],
            [400, 150]
        )

    # General Utility Functions
    @staticmethod
    def get_timestamp():
        return datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    @staticmethod
    def create_folder(folder_name):
        if not os.path.exists(folder_name):
            os.makedirs(folder_name)

    @staticmethod
    def file_exists(file_path):
        return os.path.isfile(file_path)

    @staticmethod
    def folder_exists(folder_path):
        return os.path.isdir(folder_path)

    @staticmethod
    def format_percentage(value):
        return f"{int(value)}%"

    @staticmethod
    def format_fps(fps):
        return f"{fps:.2f} FPS"

    @staticmethod
    def format_volume(volume):
        return f"Volume : {int(volume)}%"

    @staticmethod
    def format_status(status):
        return f"Status : {status}"

    @staticmethod
    def safe_int(value, default=0):
        try:
            return int(value)
        except (ValueError, TypeError):
            return default

    @staticmethod
    def safe_float(value, default=0.0):
        try:
            return float(value)
        except (ValueError, TypeError):
            return default

    @staticmethod
    def initialize_project_folders():
        folders = [
            "logs",
            "assets",
            "assets/icons",
            "assets/sounds",
            "assets/screenshots",
            "tests"
        ]

        for folder in folders:
            Helper.create_folder(folder)

    @staticmethod
    def capitalize_text(text):
        if not isinstance(text, str):
            return ""
        return text.capitalize()

    @staticmethod
    def format_time(seconds):
        minutes = int(seconds // 60)
        seconds = int(seconds % 60)
        return f"{minutes:02}:{seconds:02}"

    @staticmethod
    def bool_to_text(value):
        return "Yes" if value else "No"

    @staticmethod
    def separator(length=60):
        return "=" * length

   