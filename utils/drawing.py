"""
=========================================================
 Hand Gesture control System
---------------------------------------------------------
Drawing Utility Functions

Author : Pravalika
=========================================================
"""

import cv2

from config import *


class Drawing:
    """
    Contains reusable drawing methods
    for the application UI.
    """

    @staticmethod
    def draw_text(
        image,
        text,
        position,
        color=WHITE,
        scale=FONT_SCALE_MEDIUM,
        thickness=FONT_THICKNESS
    ):
        """
        Draw text on the image.
        """

        cv2.putText(
            image,
            text,
            position,
            cv2.FONT_HERSHEY_SIMPLEX,
            scale,
            color,
            thickness
        )


    @staticmethod
    def draw_circle(
        image,
        center,
        radius=CIRCLE_RADIUS,
        color=GREEN,
        thickness=cv2.FILLED
    ):
        """
        Draw a circle.
        """

        cv2.circle(
            image,
            center,
            radius,
            color,
            thickness
        )
    @staticmethod
    def draw_line(
        image,
        start_point,
        end_point,
        color=PURPLE,
        thickness=LINE_THICKNESS
    ):
        """
        Draw a line.
        """

        cv2.line(
            image,
            start_point,
            end_point,
            color,
            thickness
        )


    @staticmethod
    def draw_rectangle(
        image,
        start_point,
        end_point,
        color=WHITE,
        thickness=2
    ):
        """
        Draw an outlined rectangle.
        """

        cv2.rectangle(
            image,
            start_point,
            end_point,
            color,
            thickness
        )


    @staticmethod
    def draw_filled_rectangle(
        image,
        start_point,
        end_point,
        color=DARK_GRAY
    ):
        """
        Draw a filled rectangle.
        """

        cv2.rectangle(
            image,
            start_point,
            end_point,
            color,
            cv2.FILLED
        )
    @staticmethod
    def draw_volume_bar(
        image,
        x,
        y,
        width,
        height,
        bar_top,
        percentage
    ):
        """
        Draw a professional volume bar.
        """

        # Outer Border
        cv2.rectangle(
            image,
            (x, y),
            (x + width, y + height),
            WHITE,
            2
        )

        # Filled Bar
        cv2.rectangle(
            image,
            (x, bar_top),
            (x + width, y + height),
            GREEN,
            cv2.FILLED
        )

        # Percentage Text
        cv2.putText(
            image,
            f"{int(percentage)}%",
            (x - 5, y + height + 35),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.8,
            WHITE,
            2
        )


    @staticmethod
    def draw_panel(
        image,
        top_left,
        bottom_right,
        color=DARK_GRAY,
        border_color=WHITE
    ):
        """
        Draw a dashboard panel.
        """

        cv2.rectangle(
            image,
            top_left,
            bottom_right,
            color,
            cv2.FILLED
        )

        cv2.rectangle(
            image,
            top_left,
            bottom_right,
            border_color,
            2
        )
    @staticmethod
    def draw_crosshair(
        image,
        center,
        size=15,
        color=RED,
        thickness=2
    ):
        """
        Draw a crosshair at the given center.
        """

        x, y = center

        cv2.line(
            image,
            (x - size, y),
            (x + size, y),
            color,
            thickness
        )

        cv2.line(
            image,
            (x, y - size),
            (x, y + size),
            color,
            thickness
        )


    @staticmethod
    def draw_status_indicator(
        image,
        position,
        active=True
    ):
        """
        Draw a green/red status indicator.
        """

        color = GREEN if active else RED

        cv2.circle(
            image,
            position,
            8,
            color,
            cv2.FILLED
        )


    @staticmethod
    def draw_corner_frame(
        image,
        top_left,
        bottom_right,
        color=CYAN,
        length=20,
        thickness=2
    ):
        """
        Draw stylish corner lines around a rectangle.
        """

        x1, y1 = top_left
        x2, y2 = bottom_right

        # Top Left
        cv2.line(image, (x1, y1), (x1 + length, y1), color, thickness)
        cv2.line(image, (x1, y1), (x1, y1 + length), color, thickness)

        # Top Right
        cv2.line(image, (x2, y1), (x2 - length, y1), color, thickness)
        cv2.line(image, (x2, y1), (x2, y1 + length), color, thickness)

        # Bottom Left
        cv2.line(image, (x1, y2), (x1 + length, y2), color, thickness)
        cv2.line(image, (x1, y2), (x1, y2 - length), color, thickness)

        # Bottom Right
        cv2.line(image, (x2, y2), (x2 - length, y2), color, thickness)
        cv2.line(image, (x2, y2), (x2, y2 - length), color, thickness)