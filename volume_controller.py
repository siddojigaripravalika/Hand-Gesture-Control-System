"""
=========================================================
Hand Gesture Control System
---------------------------------------------------------
Windows Volume Controller

Author : Pravalika
=========================================================
"""

from ctypes import cast, POINTER

from comtypes import CLSCTX_ALL

from pycaw.pycaw import (
    AudioUtilities,
    IAudioEndpointVolume
)

from utils.logger import Logger


class VolumeController:
    """
    Controls the Windows master volume.
    """

    def __init__(self):

        self.logger = Logger()

        devices = AudioUtilities.GetSpeakers()

        interface = devices.Activate(
            IAudioEndpointVolume._iid_,
            CLSCTX_ALL,
            None
        )

        self.volume = cast(
            interface,
            POINTER(IAudioEndpointVolume)
        )

        self.min_volume, self.max_volume, _ = (
            self.volume.GetVolumeRange()
        )
    def get_volume_range(self):
        """
        Return the minimum and maximum volume.
        """

        return self.min_volume, self.max_volume


    def get_current_volume(self):
        """
        Return the current system volume (dB).
        """

        return self.volume.GetMasterVolumeLevel()


    def set_volume(self, volume_level):
        """
        Set the system volume.

        Args:
            volume_level : Volume in dB
        """

        # Keep the volume inside the valid range
        volume_level = max(
            self.min_volume,
            min(volume_level, self.max_volume)
        )

        self.volume.SetMasterVolumeLevel(
            volume_level,
            None
        )


    def get_volume_percentage(self):
        """
        Return the current volume as a percentage.
        """

        return self.volume.GetMasterVolumeLevelScalar() * 100
    def mute(self):
        """
        Mute the system volume.
        """

        self.volume.SetMute(1, None)


    def unmute(self):
        """
        Unmute the system volume.
        """

        self.volume.SetMute(0, None)


    def is_muted(self):
        """
        Check whether the system is muted.
        """

        return bool(self.volume.GetMute())


    def toggle_mute(self):
        """
        Toggle mute/unmute.
        """

        if self.is_muted():
            self.unmute()
        else:
            self.mute()


    def increase_volume(self, step=2.0):
        """
        Increase volume by the given step (dB).
        """

        current = self.get_current_volume()

        self.set_volume(current + step)


    def decrease_volume(self, step=2.0):
        """
        Decrease volume by the given step (dB).
        """

        current = self.get_current_volume()

        self.set_volume(current - step)