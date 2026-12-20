
from contextlib import suppress

from viewer.src.wifi.wifi_controller import WiFiController


class SSIDConnector:
    def __init__(self, wifi_controller:WiFiController):
        self._wifi_controller = wifi_controller

    def connect(self, ssid:str, password:str) -> str:
        try:
            with suppress(Exception):
                self._wifi_controller.delete_connection(ssid)

            return self._wifi_controller.connect(ssid, password)
        except Exception as e:
            return f'Wifi Connect Error: {str(e)}'

