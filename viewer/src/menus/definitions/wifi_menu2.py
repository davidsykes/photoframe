from typing import Any

from common.src.system_operations import SystemOperations
from viewer.src.menus.framework.menu_items.menu_button_text import MenuButtonText
from viewer.src.menus.framework.menu_items.menu_text import MenuText
from viewer.src.menus.framework.photo_frame_menu import PhotoFrameMenu
from viewer.src.wifi.ssid_connector import SSIDConnector


class WiFiMenu2(PhotoFrameMenu):
    def __init__(self,
                 system_operations:SystemOperations,
                 ssid_connector:SSIDConnector,
                 photo_types:list[str]):
        self._system_operations = system_operations
        self._ssid_connector = ssid_connector
        self._photo_types = photo_types
        self._ptargets = ['ParkAvenue', 'TALKTALK589D1A', 'a907']
        self._ptargets2 = [self.try1, self.try2, self.try3]
        self._ptarget3 = ['ParkAvenue', 'TALKTALK589D1A', '?thisisthe']

        self._base_buttons:list[Any] = []

        for idx, x in enumerate(self._ptargets):
            self.add_button(idx, x)

        super().__init__(self._base_buttons, False)

    def add_button(self, i:int, target:str):
        self._base_buttons.append(MenuButtonText(f'Try {target}',
                           action=self._ptargets2[i],
                           position=(10, (i+1)*20),
                           size=(10,5)))
        ptype = self.get_ptype(i)
        self._base_buttons.append(MenuText(f'P={ptype}', (30, (i+1)*20)))

    def initialise(self):
        pass

    def get_ptype(self, i:int):
        if len(self._photo_types) >= i+1:
            return self._ptarget3[i] + self._photo_types[i]
        return 'unkown type'

    def try1(self):
        self.try0(self._ptargets[0], self.get_ptype(0), self._base_buttons[1])

    def try2(self):
        self.try0(self._ptargets[1], self.get_ptype(1), self._base_buttons[3])

    def try3(self):
        self.try0(self._ptargets[2], self.get_ptype(2), self._base_buttons[5])

    def try0(self, target:str, type:str, status_:MenuText):
        self._system_operations.log(f'Try {target} with type {type}')
        result = self._ssid_connector.connect(target, type)
        self._system_operations.log(f'Try 1 result = "{result}"')
        status_.update_text(result)

    def ok(self):
        pass