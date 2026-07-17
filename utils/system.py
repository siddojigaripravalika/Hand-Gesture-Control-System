"""
=========================================================
Hand Gesture Control System
---------------------------------------------------------
System Utility Functions

Author : Pravalika
=========================================================
"""

import platform
import socket

import cv2


class System:
    """
    Utility functions related to the operating system.
    """

    @staticmethod
    def get_os_name():
        """
        Returns the operating system name.

        Example:
            Windows
            Linux
            Darwin (macOS)
        """

        return platform.system()


    @staticmethod
    def get_os_version():
        """
        Returns the operating system version.
        """

        return platform.version()


    @staticmethod
    def get_computer_name():
        """
        Returns the computer name.
        """

        return socket.gethostname()
    @staticmethod
    def get_python_version():
        """
        Returns the installed Python version.

        Example:
            3.12.5
        """

        return platform.python_version()


    @staticmethod
    def is_camera_available(camera_index=0):
        """
        Check whether the camera is available.

        Returns:
            True  -> Camera can be opened
            False -> Camera cannot be opened
        """

        camera = cv2.VideoCapture(camera_index)

        if camera.isOpened():
            camera.release()
            return True

        return False


    @staticmethod
    def get_screen_resolution():
        """
        Returns the screen resolution.

        Note:
        Uses tkinter because it is included with Python.
        """

        try:
            import tkinter as tk

            root = tk.Tk()
            root.withdraw()

            width = root.winfo_screenwidth()
            height = root.winfo_screenheight()

            root.destroy()

            return width, height

        except Exception:
            return None, None
        
    @staticmethod
    def get_current_user():
        """
        Returns the current logged-in user.
        """

        try:
            import getpass
            return getpass.getuser()
        except Exception:
            return "Unknown"


    @staticmethod
    def get_system_info():
        """
        Returns all important system information.
        """

        width, height = System.get_screen_resolution()

        return {
            "Operating System": System.get_os_name(),
            "OS Version": System.get_os_version(),
            "Computer Name": System.get_computer_name(),
            "Python Version": System.get_python_version(),
            "Current User": System.get_current_user(),
            "Screen Resolution": (
                f"{width} x {height}"
                if width and height
                else "Unknown"
            ),
            "Camera Available": System.is_camera_available()
        }        