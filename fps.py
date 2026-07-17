"""
=========================================================
Hand Gesture Control System
---------------------------------------------------------
FPS Counter

Author : Pravalika
=========================================================
"""

import time


class FPSCounter:
    """
    Calculates Frames Per Second (FPS).
    """

    def __init__(self):

        self.previous_time = 0

        self.current_time = 0

        self.fps = 0
    def update(self):
        """
        Update the FPS value.
        """

        self.current_time = time.time()

        time_difference = (
            self.current_time -
            self.previous_time
        )

        if time_difference > 0:

            self.fps = 1 / time_difference

        self.previous_time = self.current_time

        return self.fps
    def get_fps(self):
        """
        Return the current FPS.
        """

        return round(self.fps, 2)


    def reset(self):
        """
        Reset the FPS counter.
        """

        self.previous_time = 0
        self.current_time = 0
        self.fps = 0
