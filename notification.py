import cv2
import time

class Notification:

    def __init__(self):

        self.message = ""
        self.start_time = 0
        self.duration = 2

    def show(self, message):

        self.message = message
        self.start_time = time.time()

    def draw(self, image):
        """
        Draw animated notification.
        """

        elapsed = time.time() - self.start_time

        if elapsed >= self.duration:
            return

        h_img, w_img, _ = image.shape

        width = 260
        height = 45

        final_x = w_img - width - 20
        y = h_img - height - 20

        # Default position
        x = final_x

        # Slide In (0 - 0.4 sec)
        if elapsed < 0.4:
            progress = elapsed / 0.4
            x = w_img - int(progress * (width + 20))

        # Slide Out (last 0.4 sec)
        elif elapsed > self.duration - 0.4:
            progress = (elapsed - (self.duration - 0.4)) / 0.4
            x = final_x + int(progress * (width + 20))

        # Background
        cv2.rectangle(
        image,
        (x, y),
        (x + width, y + height),
        (40, 40, 40),
        -1
            )

        # Border
        cv2.rectangle(
            image,
            (x, y),
            (x + width, y + height),
            (0, 255, 0),
            2
        )

        # Text
        cv2.putText(
            image,
            self.message,
            (x + 15, y + 28),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.6,
            (255, 255, 255),
            2
        )   