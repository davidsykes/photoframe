from viewer.src.menus.framework.menu_action import MenuAction
from viewer.src.menus.framework.menu_items.menu_button_image import MenuButtonImage
from viewer.src.menus.framework.menu_items.menu_button_text import MenuButtonText
from viewer.src.menus.framework.menu_items.menu_text import MenuText
from viewer.src.menus.framework.photo_frame_menu import PhotoFrameMenu
from viewer.src.menus.framework.ui_constants import UIConstants


class IntegerValueModifierMenu(PhotoFrameMenu):
    def __init__(self, system_operations):
        self._system_operations = system_operations
        self._title =  MenuText('----------',
                                (36,10))
        self._value_display = MenuText('--',
                                       (41, 42))
        buttons = [
            self._title,
            self._value_display,
            MenuButtonImage('Value Up',
                            'viewer/src/data/arrow_circle_up.png',
                           action=self.value_up,
                           rect_xywh=(40,
                                      30,
                                      UIConstants.BUTTON_WIDTH,
                                      UIConstants.BUTTON_HEIGHT)
                            ),
            MenuButtonImage('Value Down',
                            'viewer/src/data/arrow_circle_down.png',
                           action=self.value_down,
                           rect_xywh=(40,
                                      50,
                                      UIConstants.BUTTON_WIDTH,
                                      UIConstants.BUTTON_HEIGHT)
                            ),
            MenuButtonText('Ok',
                           rect_xywh=(38,
                                      60,
                                      UIConstants.BUTTON_WIDTH,
                                      UIConstants.BUTTON_HEIGHT),
                            action=self.ok)
        ]
        super().__init__(buttons, False)
        self.get_value = None
        self.set_value = None
        self.display_value = 0

    def setup(self, title, getter, setter):
        self._title.update_text(title)
        self.get_value = getter
        self.set_value = setter
        self.update_display_value(getter())

    def update_display_value(self, display_value):
        self.display_value = int(display_value)
        self.update_display_value_text()

    def update_display_value_text(self):
        self._value_display.update_text(
            str(self.display_value)
        )

    def value_up(self):
        self._system_operations.log(
            f'UP "{self.display_value}" {type(self.display_value)}')
        self.update_display_value(
            self.display_value + 1)

    def value_down(self):
        self._system_operations.log(
            f'DOWN "{self.display_value}" {type(self.display_value)}')
        if self.display_value > 0:
            self.update_display_value(
                self.display_value - 1)

    def ok(self):
        self.set_value(self.display_value)
        return MenuAction.BACK
