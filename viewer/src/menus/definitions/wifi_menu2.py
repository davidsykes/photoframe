from typing import Any

from common.src.system_operations import SystemOperations
from viewer.src.menus.framework.menu_items.menu_button_text import MenuButtonText
from viewer.src.menus.framework.menu_items.menu_text import MenuText
from viewer.src.menus.framework.photo_frame_menu import PhotoFrameMenu
from viewer.src.menus.framework.ui_constants import UIConstants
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

        self._base_buttons:list[Any] = []
        self._base_buttons.append(MenuButtonText('Try Parkavenue',
                           action=self.try1,
                           position=(10, 20),
                           size=(10,5)))
        ptype = self.get_ptype(0)
        self._base_buttons.append(MenuText(f'P={ptype}', (30, 20)))

        super().__init__(self._base_buttons, False)

    def initialise(self):
        pass

    def get_ptype(self, i:int):
        if len(self._photo_types) >= i+1:
            return self._photo_types[i]
        return 'unkown type'

    def try1(self):
        self.try0(self._ptargets[0], self.get_ptype(0), self._base_buttons[1])

    def try0(self, target:str, type:str, status_:MenuText):
        self._system_operations.log(f'Try {target} with type {type}')
        result = self._ssid_connector.connect(target, type)
        self._system_operations.log(f'Try 1 result = "{result}"')
        status_.update_text(result)


    def ok(self):
        pass