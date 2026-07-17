"""
=========================================================
Hand Gesture Control System
---------------------------------------------------------
User Interface Module

Author : Pravalika
=========================================================
"""

import cv2

from config import *

from utils.drawing import Drawing
from utils.helper import Helper


class UI:
    """
    Handles all drawing operations
    for the application UI.
    """

    def __init__(self):

        self.drawer = Drawing()

        # Load Icons
        self.browser_icon = cv2.imread(
            "assets/icons/browser.png",
            cv2.IMREAD_UNCHANGED
        )
       

        self.camera_icon = cv2.imread(
            "assets/icons/camera.png",
            cv2.IMREAD_UNCHANGED
        )
       

        self.calculator_icon = cv2.imread(
            "assets/icons/calculator.png",
            cv2.IMREAD_UNCHANGED
        )
       

        self.mute_icon = cv2.imread(
            "assets/icons/mute.png",
            cv2.IMREAD_UNCHANGED
        )
        

        self.volume_icon = cv2.imread(
            "assets/icons/volume.png",
            cv2.IMREAD_UNCHANGED
        )
        
    def draw_icon(
    self,
    image,
    icon,
    x,
    y
    ):
        """
        Draw a PNG icon with transparency.
        """

        if icon is None:
            return

            # Resize icon
        icon = cv2.resize(icon, (40, 40))

        h, w = icon.shape[:2]

        # If icon has transparency
        if icon.shape[2] == 4:

            alpha = icon[:, :, 3] / 255.0

            for c in range(3):
                image[y:y+h, x:x+w, c] = (
                    alpha * icon[:, :, c] +
                    (1 - alpha) * image[y:y+h, x:x+w, c]
                )

        else:
            image[y:y+h, x:x+w] = icon

    def draw_volume_bar(
        self,
        image,
        bar_height,
        volume_percent
    ):
        """
        Draw the volume bar and percentage.
        """
        bar_top = 230
        bar_bottom = 480
        # Outer bar
        cv2.rectangle(
            image,
            (50, bar_top),
            (85, bar_bottom),
            BLUE,
            3
        )

        # Filled bar
        cv2.rectangle(
            image,
            (50, int(bar_height + 80)),
            (85, bar_bottom),
            GREEN,
            cv2.FILLED
        )

        # Percentage
        cv2.putText(
            image,
            f"{int(volume_percent)}%",
            (35, bar_bottom + 30),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.8,
            WHITE,
            2
        )
    def draw_fps(self, image, fps):
        """
        Draw the FPS on the screen.
        """

        cv2.putText(
            image,
            f"FPS : {fps:.2f}",
            (20, 90),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.8,
            YELLOW,
            2
        )

    def draw_title(self, image):
        cv2.putText(
            image,
            "Hand Gesture Control System",
            (20, 40),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.65,
            CYAN,
            2
        )
    def draw_info_panel(
        self,
        image
    ):
        """
        Draw a simple information panel.
        """

        cv2.rectangle(
            image,
            (10, 10),
            (350, 175),
            (35, 35, 35),
        cv2.FILLED
        )

        cv2.rectangle(
            image,
            (10, 10),
            (350, 175),
            CYAN,
            2
        )
    def draw_gesture(self, image, gesture):
        """
        Draw the detected gesture.
        """

        cv2.putText(
            image,
            f"Gesture : {gesture}",
            (20, 120),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.7,
            GREEN,
            2
        )

    def draw_status(self, image, status):
        """
        Draw the tracking status.
        """

        color = GREEN if status == "Tracking" else RED

        cv2.putText(
            image,
            f"Status : {status}",
            (20, 150),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.7,
            color,
            2
        )
    def draw_all(
        self,
        image,
        fps,
        gesture,
        status,
        bar_height,
        volume_percent,
        icon=None
    ):
        """
        Draw the complete application UI.
        """

        self.draw_info_panel(image)

        self.draw_title(image)

        self.draw_fps(image, fps)

        self.draw_gesture(image, gesture)

        self.draw_status(image, status)

        self.draw_volume_bar(
            image,
            bar_height,
            volume_percent
        )
        if icon is not None:
            self.draw_icon(
            image,
            icon,
            260,
            190
        )

        return image