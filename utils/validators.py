"""
=========================================================
Hand Gesture Control System
---------------------------------------------------------
Validation Utility Functions

Author : Pravalika
=========================================================
"""


class Validator:
    """
    Contains validation methods used
    throughout the application.
    """

    @staticmethod
    def is_number(value):
        """
        Check whether the value is a number.

        Returns:
            True  -> Valid number
            False -> Invalid number
        """

        return isinstance(value, (int, float))


    @staticmethod
    def is_percentage(value):
        """
        Check whether a percentage
        is between 0 and 100.
        """

        if not Validator.is_number(value):
            return False

        return 0 <= value <= 100


    @staticmethod
    def is_positive(value):
        """
        Check whether a value
        is positive.
        """

        if not Validator.is_number(value):
            return False

        return value >= 0
    
    @staticmethod
    def is_distance_valid(distance):
        """
        Check whether the finger distance is valid.
        """

        if not Validator.is_number(distance):
            return False

        return distance >= 0


    @staticmethod
    def is_camera_index_valid(index):
        """
        Check whether the camera index is valid.
        """

        if not isinstance(index, int):
            return False

        return index >= 0


    @staticmethod
    def is_volume_range_valid(min_volume, max_volume):
        """
        Check whether the volume range is valid.
        """

        if not Validator.is_number(min_volume):
            return False

        if not Validator.is_number(max_volume):
            return False

        return min_volume < max_volume


    @staticmethod
    def is_landmark_valid(landmark):
        """
        Check whether a landmark is valid.

        A valid landmark must contain:
        [id, x, y]
        """

        if not isinstance(landmark, list):
            return False

        if len(landmark) != 3:
            return False

        return True
    @staticmethod
    def is_frame_valid(frame):
        """
        Check whether an image frame is valid.
        """

        return frame is not None


    @staticmethod
    def is_fps_valid(fps):
        """
        Check whether FPS is valid.
        """

        if not Validator.is_number(fps):
            return False

        return fps >= 0


    @staticmethod
    def is_resolution_valid(width, height):
        """
        Check whether screen resolution is valid.
        """

        if not Validator.is_positive(width):
            return False

        if not Validator.is_positive(height):
            return False

        return width > 0 and height > 0


    @staticmethod
    def validate_all(*conditions):
        """
        Returns True only if all conditions are True.
        """

        return all(conditions)
    