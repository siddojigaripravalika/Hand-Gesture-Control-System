"""
=========================================================
Hand Gesture Control System
---------------------------------------------------------
Main Application

Author : Pravalika
=========================================================
"""

import cv2
import os
import subprocess
import webbrowser
import time
from datetime import datetime
from config import *
from hand_tracker import HandTracker
from volume_controller import VolumeController
from gesture import GestureRecognizer
from fps import FPSCounter
from ui import UI
from utils.helper import Helper
from notification import Notification

def main():
    """
    Main application entry point.
    """

    # Initialize Webcam
    cap = cv2.VideoCapture(0)
    cap.set(cv2.CAP_PROP_FRAME_WIDTH, CAMERA_WIDTH)
    cap.set(cv2.CAP_PROP_FRAME_HEIGHT, CAMERA_HEIGHT)

    # Initialize Modules
    detector = HandTracker(
    max_hands=MAX_HANDS,
    detection_confidence=DETECTION_CONFIDENCE,
    tracking_confidence=TRACKING_CONFIDENCE
    )

    volume = VolumeController()

    gesture = GestureRecognizer()

    fps_counter = FPSCounter()

    ui = UI()
    current_icon = None
    notification = Notification()
    # Create screenshots folder if it doesn't exist
    os.makedirs("screenshots", exist_ok=True)
    # Prevent taking multiple screenshots continuously

    # Screenshot timer
    thumbs_up_start = None

    # Prevent multiple screenshots
    screenshot_taken = False

    # Prevent opening browser multiple times
    browser_opened = False

    # Browser gesture timer
    browser_start_time = None

    calculator_opened = False

    last_screenshot_time = 0

    # Get system volume range
    min_volume, max_volume = volume.get_volume_range()

    # Variable for smooth volume control
    previous_volume = min_volume

    # Gesture Stability Variables
    last_gesture = "Unknown"
    gesture_count = 0
    stable_gesture = "Unknown"

    # Mute State
    is_muted = False

    # Main Application Loop
    while True:

        # Read a frame from webcam
        success, image = cap.read()

        # Flip image for mirror effect
        image = cv2.flip(image, 1)

        # Detect Hand
        image = detector.find_hands(image)

        # Get hand landmarks
        landmark_list = detector.find_position(
            image,
            draw=False
        )

        # If no hand is detected, display UI and continue
        if len(landmark_list) == 0:

            fps_counter.update()

            ui.draw_all(
                image=image,
                fps=fps_counter.get_fps(),
                gesture="Unknown",
                status="No Hand",
                bar_height=400,
                volume_percent=0
            )

            cv2.imshow(WINDOW_TITLE, image)

            if cv2.waitKey(1) & 0xFF == EXIT_KEY:
                break

            continue

        # Get Thumb and Index Finger
        thumb_tip = detector.get_finger_tip(
            landmark_list,
            4
        )

        index_tip = detector.get_finger_tip(
            landmark_list,
            8
        )

        # Safety check
        if thumb_tip is None or index_tip is None:
            continue

        # Extract coordinates
        x1, y1 = thumb_tip[1], thumb_tip[2]
        x2, y2 = index_tip[1], index_tip[2]

        # Midpoint
        center_x = (x1 + x2) // 2
        center_y = (y1 + y2) // 2

        # Draw thumb point
        cv2.circle(
            image,
            (x1, y1),
            10,
            PURPLE,
            cv2.FILLED
        )

        # Draw index point
        cv2.circle(
            image,
            (x2, y2),
            10,
            PURPLE,
            cv2.FILLED
        )

        # Draw line
        cv2.line(
            image,
            (x1, y1),
            (x2, y2),
            PURPLE,
            3
        )

        # Draw midpoint
        cv2.circle(
            image,
            (center_x, center_y),
            8,
            GREEN,
            cv2.FILLED
        )

        # Calculate Distance
        distance = Helper.calculate_distance(
            x1,
            y1,
            x2,
            y2
        )
        fingers = detector.fingers_up(
        landmark_list
        )
        current_gesture = gesture.recognize(fingers)

        # Select icon based on gesture
        current_icon = None

        if current_gesture == gesture.THUMBS_UP:
            current_icon = ui.camera_icon

        elif current_gesture == gesture.THREE_FINGERS:
            current_icon = ui.browser_icon

        elif current_gesture == gesture.PEACE:
            current_icon = ui.calculator_icon

        elif current_gesture == gesture.CLOSED_FIST:
            current_icon = ui.mute_icon

        elif current_gesture == gesture.PINCH:
            current_icon = ui.volume_icon 

        # Screenshot Gesture (Hold for 1 second)
        if current_gesture == gesture.THUMBS_UP:

         # Start timer when thumbs up is first detected
            if thumbs_up_start is None:
                thumbs_up_start = time.time()

            # Hold gesture for 1 second
            elif (
                time.time() - thumbs_up_start >= 1
                and not screenshot_taken
                and time.time() - last_screenshot_time >= 3
                ):

                filename = datetime.now().strftime("%Y%m%d_%H%M%S") + ".png"

                filepath = os.path.join("screenshots", filename)

                cv2.imwrite(filepath, image)

                notification.show(" Screenshot Captured")

                screenshot_taken = True
                last_screenshot_time = time.time()

        else:
            thumbs_up_start = None
            screenshot_taken = False

        # Open Browser Gesture
        if current_gesture == gesture.THREE_FINGERS:

            if browser_start_time is None:
                browser_start_time = time.time()

            elif time.time() - browser_start_time >= 2:

             if not browser_opened:
                    webbrowser.open("https://www.google.com")
                    notification.show("Browser Opened")
                    browser_opened = True
        else:
            browser_start_time = None
            browser_opened = False

        # Peace Gesture -> Open Calculator
        if current_gesture == gesture.PEACE:

            if not calculator_opened:
                subprocess.Popen("calc.exe")
                notification.show(" Calculator Opened")
                calculator_opened = True
        else:
            calculator_opened = False

        # Gesture Stability Logic
        if current_gesture == last_gesture:
            gesture_count += 1
        else:
            gesture_count = 1
            last_gesture = current_gesture

        # Accept the gesture only after 5 consecutive frames
        if gesture_count >= GESTURE_STABILITY_FRAMES:
            stable_gesture = current_gesture

        # Closed Fist -> Toggle Mute
        if stable_gesture == gesture.CLOSED_FIST:

            if not is_muted:
                volume.mute()
                notification.show("Muted")
                is_muted = True
        else:
            if is_muted:
                volume.unmute()
                notification.show("Unmuted")
                is_muted = False

        # Convert Distance
        volume_level = Helper.distance_to_volume(
            distance,
            MIN_DISTANCE,
            MAX_DISTANCE,
            min_volume,
            max_volume
        )
        # Smooth the volume
        volume_level = previous_volume + (volume_level - previous_volume) * 0.2
        previous_volume = volume_level

        volume_percent = Helper.distance_to_percentage(
            distance,
            MIN_DISTANCE,
            MAX_DISTANCE
        )

        bar_height = Helper.distance_to_bar(
            distance,
            MIN_DISTANCE,
            MAX_DISTANCE
        )

        # Keep percentage within range
        volume_percent = Helper.clamp(
            volume_percent,
            0,
            100
        )

        # Update Windows Volume
        # Only when Pinch gesture is detected
        if current_gesture == gesture.PINCH:
            volume.set_volume(volume_level)

        # Recognize Gesture
        current_gesture = gesture.recognize(
        fingers
        )

        # Update FPS
        fps_counter.update()

        # Draw Complete UI
        ui.draw_all(
            image=image,
            fps=fps_counter.get_fps(),
            gesture=stable_gesture,
            status="Tracking",
            bar_height=bar_height,
            volume_percent=volume_percent,
             icon=current_icon
        )
        notification.draw(image)

        # Display Output Window
        cv2.imshow(
            WINDOW_TITLE,
            image
        )

        # Keyboard Input
        key = cv2.waitKey(1) & 0xFF
        if key == EXIT_KEY:
            break

    # Cleanup
    cap.release()
    cv2.destroyAllWindows()

# Program Entry Point
if __name__ == "__main__":
    main()

