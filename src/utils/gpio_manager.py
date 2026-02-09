import pygame
from RPi import GPIO


class GPIOManager:
    def __init__(
        self,
        on_take_photo,
        on_delete_last_frame,
        on_preview=(),
        on_delete_project=(),
        on_export=(),
    ):
        self.actions = {
            22: on_take_photo,
            27: on_delete_last_frame,
            17: on_preview,
            2: on_delete_project,
            4: on_export,
        }

        GPIO.setmode(GPIO.BCM)

        for pin in self.actions:
            GPIO.setup(pin, GPIO.IN, pull_up_down=GPIO.PUD_UP)
            GPIO.add_event_detect(
                pin,
                GPIO.FALLING,
                callback=self._callback,
                bouncetime=250
            )

    def get_action(self, pin):
        return self.actions.get(pin)

    def _callback(self, channel):
        pygame.event.post(
            pygame.event.Event(
                pygame.USEREVENT,
                {"action": "gpio", "pin": channel}
            )
        )
