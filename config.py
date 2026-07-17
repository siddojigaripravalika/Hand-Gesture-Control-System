"""
=========================================================
Hand Gesture Control System
---------------------------------------------------------
Configuration File

Author : Pravalika
Language : Python
=========================================================
"""

# PROJECT INFORMATION
PROJECT_NAME = "Hand Gesture Control System"

PROJECT_VERSION = "2.0.0"

AUTHOR = "Pravalika"

WINDOW_TITLE = "Hand Gesture Control System"


# CAMERA SETTINGS
CAMERA_INDEX = 0

CAMERA_WIDTH = 1280

CAMERA_HEIGHT = 720

CAMERA_FPS = 30

FLIP_CAMERA = True


# MEDIAPIPE SETTINGS
MAX_HANDS = 1

DETECTION_CONFIDENCE = 0.75

TRACKING_CONFIDENCE = 0.75

MODEL_COMPLEXITY = 1

STATIC_IMAGE_MODE = False


# GESTURE SETTINGS
# Minimum distance between thumb and index finger
# (pixels)
MIN_DISTANCE = 20

# Maximum distance between thumb and index finger
MAX_DISTANCE = 220

# Distance smoothing
SMOOTHING_FACTOR = 5

# Number of consecutive frames required
# before accepting a gesture
GESTURE_STABILITY_FRAMES = 5

# Gesture cooldown (seconds)
GESTURE_COOLDOWN = 0.50


# AUDIO SETTINGS
DEFAULT_VOLUME = 50

MIN_VOLUME_PERCENT = 0

MAX_VOLUME_PERCENT = 100

ENABLE_SMOOTH_VOLUME = True


# PERFORMANCE SETTINGS
SHOW_FPS = True

FPS_UPDATE_INTERVAL = 10

# ENABLE_LOGGING = True

ENABLE_DEBUG = False


# WINDOW SETTINGS
WINDOW_RESIZABLE = True

WINDOW_FULLSCREEN = False

SHOW_STATUS_BAR = True


# COLOR SETTINGS (BGR Format for OpenCV)
WHITE = (255, 255, 255)

BLACK = (0, 0, 0)

RED = (0, 0, 255)

GREEN = (0, 255, 0)

BLUE = (255, 0, 0)

YELLOW = (0, 255, 255)

CYAN = (255, 255, 0)

MAGENTA = (255, 0, 255)

ORANGE = (0, 165, 255)

PURPLE = (255, 0, 255)

GRAY = (128, 128, 128)

DARK_GRAY = (50, 50, 50)

LIGHT_GRAY = (200, 200, 200)


# UI SETTINGS
FONT = 0

FONT_SCALE_SMALL = 0.6

FONT_SCALE_MEDIUM = 0.8

FONT_SCALE_LARGE = 1.0

FONT_THICKNESS = 2

LINE_THICKNESS = 3

CIRCLE_RADIUS = 8

WINDOW_PADDING = 20

PANEL_BORDER_RADIUS = 10


# KEYBOARD SHORTCUTS
EXIT_KEY = ord("q")

RESET_KEY = ord("r")

FULLSCREEN_KEY = ord("f")

MUTE_KEY = ord("m")


# FILE PATHS
ICON_FOLDER = "assets/icons"

SOUND_FOLDER = "assets/sounds"

SCREENSHOT_FOLDER = "screenshots"

# LOG_FILE = "application.log"