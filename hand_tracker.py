"""
=========================================================
Hand Gesture Control System
---------------------------------------------------------
Hand Tracking Module

Author : Pravalika
=========================================================
"""

import cv2
import mediapipe as mp

from config import *

from utils.logger import Logger
from utils.validators import Validator


class HandTracker:
    """
    Detects and tracks hands using MediaPipe.
    """

    def __init__(
        self,
        mode=False,
        max_hands=MAX_HANDS,
        detection_confidence=DETECTION_CONFIDENCE,
        tracking_confidence=TRACKING_CONFIDENCE
    ):

        self.mode = mode
        self.max_hands = max_hands
        self.detection_confidence = detection_confidence
        self.tracking_confidence = tracking_confidence

        self.logger = Logger()

        self.mp_hands = mp.solutions.hands

        self.hands = self.mp_hands.Hands(
            static_image_mode=self.mode,
            max_num_hands=self.max_hands,
            min_detection_confidence=self.detection_confidence,
            min_tracking_confidence=self.tracking_confidence
        )

        self.mp_draw = mp.solutions.drawing_utils

        self.results = None
    def find_hands(self, image, draw=True):
        """
        Detect hands in the given image.

        Args:
            image : Input webcam frame
            draw  : Draw hand landmarks

        Returns:
            Image with detected hands
        """

        if not Validator.is_frame_valid(image):
            self.logger.error("Invalid image frame.")
            return image

        # Convert BGR image to RGB
        rgb_image = cv2.cvtColor(
            image,
            cv2.COLOR_BGR2RGB
        )

        # Detect hands
        self.results = self.hands.process(
            rgb_image
        )

        # Draw landmarks
        if self.results.multi_hand_landmarks:

            for hand_landmarks in self.results.multi_hand_landmarks:

                if draw:

                    self.mp_draw.draw_landmarks(
                        image,
                        hand_landmarks,
                        self.mp_hands.HAND_CONNECTIONS
                    )

        return image
    def find_position(
        self,
        image,
        hand_number=0,
        draw=True
    ):
        """
        Extract landmark positions for a detected hand.

        Returns:
            List containing:
            [id, x, y]
        """

        landmark_list = []

        if not self.results:
            return landmark_list

        if not self.results.multi_hand_landmarks:
            return landmark_list

        if hand_number >= len(self.results.multi_hand_landmarks):
            return landmark_list

        hand = self.results.multi_hand_landmarks[
            hand_number
        ]

        image_height, image_width, _ = image.shape

        for landmark_id, landmark in enumerate(
            hand.landmark
        ):

            x = int(landmark.x * image_width)
            y = int(landmark.y * image_height)

            landmark_list.append(
                [landmark_id, x, y]
            )

            if draw:

                cv2.circle(
                    image,
                    (x, y),
                    5,
                    (255, 0, 255),
                    cv2.FILLED
                )

        return landmark_list
    def get_landmark(self, landmark_list, landmark_id):
        """
        Return a specific landmark.

        Args:
            landmark_list : List of landmarks
            landmark_id   : Landmark ID

        Returns:
            [id, x, y] or None
        """

        if not landmark_list:
            return None

        if landmark_id < 0 or landmark_id >= len(landmark_list):
            return None

        return landmark_list[landmark_id]


    def get_finger_tip(self, landmark_list, finger_tip_id):
        """
        Return the fingertip landmark.

        Finger Tip IDs:
            Thumb  -> 4
            Index  -> 8
            Middle -> 12
            Ring   -> 16
            Pinky  -> 20
        """

        return self.get_landmark(
            landmark_list,
            finger_tip_id
        )
    def fingers_up(self, landmark_list):
        """
        Determine which fingers are up.
        Returns:
            List of five values.
            1 = Finger is up
            0 = Finger is down
            Order:
            [Thumb, Index, Middle, Ring, Pinky]
        """

        if len(landmark_list) != 21:
            return []

        fingers = []

        # Thumb
        if landmark_list[4][1] < landmark_list[3][1]:
            fingers.append(1)
        else:
            fingers.append(0)

        # Remaining fingers
        finger_tips = [8, 12, 16, 20]

        for tip in finger_tips:

            if landmark_list[tip][2] < landmark_list[tip - 2][2]:
                fingers.append(1)
            else:
                fingers.append(0)

        return fingers
