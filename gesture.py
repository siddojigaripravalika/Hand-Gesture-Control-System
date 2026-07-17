"""
=========================================================
Hand Gesture Control System
---------------------------------------------------------
Gesture Recognition Module

Author : Pravalika
=========================================================
"""

from config import *


class GestureRecognizer:
    """
    Recognizes different hand gestures.
    """

    def __init__(self):

        self.OPEN_HAND = "Open Hand"

        self.CLOSED_FIST = "Closed Fist"

        self.POINTING = "Pointing"

        self.PINCH = "Pinch"

        self.THUMBS_UP = "Thumbs Up"

        self.PEACE = "Peace"

        self.THREE_FINGERS = "Three Fingers"

        self.UNKNOWN = "Unknown"
    def recognize(self, fingers):
        """
        Recognize the hand gesture.

        Args:
            fingers : List returned by fingers_up()

        Returns:
            Gesture name
        """

        if len(fingers) != 5:
            return self.UNKNOWN

        # Open Hand
        if fingers == [1, 1, 1, 1, 1]:
            return self.OPEN_HAND

        # Closed Fist
        if fingers == [0, 0, 0, 0, 0]:
            return self.CLOSED_FIST

        # Pointing
        if fingers == [0, 1, 0, 0, 0]:
            return self.POINTING
        
        # Thumbs Up
        if fingers == [1, 0, 0, 0, 0]:
            return self.THUMBS_UP
        
        # Peace
        if fingers == [0, 1, 1, 0, 0]:
            return self.PEACE
        
        # Thumb + Index
        if fingers == [1, 1, 0, 0, 0]:
            return self.PINCH

        # Three Fingers
        if fingers == [0, 1, 1, 1, 0]:
            return self.THREE_FINGERS
        # Otherwise
        return self.UNKNOWN
    def is_pinch(self, distance, threshold=30):
        """
        Check whether the thumb and index finger
        are close enough to form a pinch gesture.

        Args:
            distance : Distance between thumb and index finger
            threshold : Maximum distance for a pinch

        Returns:
            True if pinch is detected, otherwise False.
        """

        if distance < 0:
            return False

        return distance <= threshold
    def is_known_gesture(self, gesture):
        """
        Check whether the gesture is supported.
        """

        return gesture in [
            self.OPEN_HAND,
            self.CLOSED_FIST,
            self.POINTING,
            self.PINCH,
            self.THUMBS_UP,
            self.PEACE
        ]


    def get_gesture_description(self, gesture):
        """
        Return a description for the gesture.
        """

        descriptions = {
            self.OPEN_HAND: "All fingers are extended.",
            self.CLOSED_FIST: "All fingers are folded.",
            self.POINTING: "Only the index finger is extended.",
            self.PINCH: "Thumb and index finger are close together.",
            self.THUMBS_UP: "Thumb is raised while other fingers are folded.",
            self.PEACE: "Peace gesture detected.",
            self.UNKNOWN: "Gesture not recognized."
        }

        return descriptions.get(
            gesture,
            "No description available."
        )