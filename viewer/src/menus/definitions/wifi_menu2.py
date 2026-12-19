from common.src.system_operations import SystemOperations
from viewer.src.menus.framework.menu_items.menu_button_text import MenuButtonText
from viewer.src.menus.framework.menu_items.menu_text import MenuText
from viewer.src.menus.framework.photo_frame_menu import PhotoFrameMenu
from viewer.src.menus.framework.ui_constants import UIConstants
from viewer.src.wifi.ssid_connector import SSIDConnector


class WiFiMenu2(PhotoFrameMenu):
    def __init__(self,
                 system_operations:SystemOperations,
                 ssid_connector:SSIDConnector):
        self._system_operations = system_operations
        self._ssid_connector = ssid_connector
        # self._status_text = MenuText('initialising...', (10, 5))
        # self._ssid_text = MenuText('...', (10, 10))
        # self._ssid = ''
        # self._password_text = MenuText('...', (10, 15))
        # self._password = ''
        self._attempts = [
            ('SSID1', 'PWD1'),
            ('SSID2', 'PWD2')
        ]
        self._statuses = self.create_statuses()
        print(f'WiFiMenu2: statuses = {self._statuses}')
        print(f'WiFiMenu2: statuses = {self._statuses[0]}')
        self._base_buttons = [ # type: ignore
            # self._status_text,
            # self._ssid_text,
            # self._password_text,
            MenuButtonText('Try 1',
                           action=self.try1,
                           position=(10, 20),
                           size=UIConstants.SMALL_BUTTON_SIZE),
            self._statuses[0],
            MenuButtonText('Ok',
                           action=self.ok,
                           position=(10, 40),
                           size=UIConstants.SMALL_BUTTON_SIZE)]
        # self.add_wifi_buttons(wifi)
        # self._status_info = []
        super().__init__(self._base_buttons, False)

    def initialise(self):
        pass
    #     self._system_operations.log('Initialising network connections')
    #     hotspots = self._hotspot_elucidator.list_network_connections()
    #     self._system_operations.log(f'hotspots status = "{hotspots.status}"')
    #     self._system_operations.log(f'hotspots connections "{hotspots.networks}"')
    #     self._status_text.update_text(hotspots.status)
    #     self.add_networks(hotspots.networks)
    #     self._ssid = ''
    #     self._password = ''

    def create_statuses(self) -> list[MenuText]:
        return [MenuText(f'Initialising {i[1]}', (10, 5)) for i in self._attempts]

    def try1(self):
        self.try0(self._attempts[0], self._statuses[0])

    def try0(self, attempt:tuple[str, str], status_:MenuText):
        self._system_operations.log(f'Try {attempt[0]} with password {attempt[1]}')
        result = self._ssid_connector.connect(attempt[0], attempt[1])
        self._system_operations.log(f'Try 1 result = "{result}"')
        status_.update_text(result)

    # def render(self, display):
    #     for s in self._status_info:
    #         display.print_text(s)
    #     PhotoFrameMenu.render(self, display)

    # def add_wifi_buttons(self, wifi:str):
    #     wifis = wifi.split(',') if wifi else []
    #     y = 30
    #     for w in wifis:
    #         self._system_operations.log(
    #             f'add wifi {w}')
    #         self._base_buttons.append(
    #             MenuButtonText(w,
    #                            action=partial(self.select_wifi, w),
    #                            position=(10, y),
    #                            size=UIConstants.SMALL_BUTTON_SIZE)
    #                            )
    #         y += UIConstants.SMALL_BUTTON_SIZE[1] + 5

    # def select_wifi(self, wifi):
    #     self._password += wifi
    #     self._password_text.update_text(self._password)

    # def add_networks(self, networks):
    #     x = 50
    #     y = 20
    #     buttons = self._base_buttons.copy()
    #     for network in networks:
    #         buttons.append(
    #             MenuButtonText(network,
    #                            action=partial(self.select_network, network),
    #                            position=(x, y),
    #                            size=UIConstants.SMALL_BUTTON_SIZE)
    #                            )
    #         y += UIConstants.SMALL_BUTTON_SIZE[1] + 2
    #     super().__init__(buttons, self.is_image_enabled)

    # def select_network(self, network):
    #     self._ssid = network
    #     self._ssid_text.update_text(self._ssid)

    def ok(self):
        pass
        # self._status_info.append(f'SSID={self._ssid}')
        # self._status_info.append(f'PWD={self._password}')
        # result = self._ssid_connector.connect(self._ssid, self._password)
        # for r in result.splitlines():
        #     self._status_info.append(r)