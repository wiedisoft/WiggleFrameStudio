import pygame

import resources.core as core
import resources.styles as styles
from ui.components.text_box import TextBox


def show_dialog(screen, message, y=0.8):
    message = TextBox(
        core.translate.t(message),
        font_path=styles.FONT,
        font_size=styles.FONT_DIALOG,
        color=styles.COLOR_TITLE,
        x=0.5,
        y=y,
        centered=True
    )

    if core.config.input_mode == "keyboard":
        button_yes = "RETURN"
        button_no = "BACKSPACE"
    else:
        button_yes = "\uf030"
        button_no = "\uf060"

    choose_option = TextBox(
        core.translate.t("dialogs.yes_no", button_yes=button_yes, button_no=button_no),
        font_path=styles.FONT,
        font_size=styles.FONT_SMALL,
        color=styles.COLOR_SUB_TITLE,
        x=0.5,
        y=0.85,
        centered=True
    )

    message.draw(screen)
    choose_option.y = message.y + 0.05
    choose_option.draw(screen)
    pygame.display.flip()

    return wait_for_interaction()


def wait_for_interaction():
    keymap = {
        pygame.K_ESCAPE: "escape",
        pygame.K_RETURN: "return",
        pygame.K_BACKSPACE: "backspace",
    }

    from utils.gpio_manager import GPIOManager
    gpio = GPIOManager(
        on_take_photo=lambda: "return",
        on_delete_last_frame=lambda: "backspace"
    )

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                exit()

            if event.type == pygame.KEYDOWN:
                action = keymap.get(event.key)
                if action:
                    return action

            if event.type == pygame.USEREVENT and getattr(event, "action",
                                                          None) == "gpio":
                pin = event.pin
                callback = gpio.get_action(pin)
                if callback:
                    return callback()
