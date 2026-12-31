import os
import time
from viewer.src.display.display_protocol import DisplayProtocol
from viewer.src.display.pygame_image import PygameImage
from viewer.src.viewer_exit_exception import ViewerExitException

class PCSystemDisplay(DisplayProtocol):
    def __init__(self, event_emulator):
        self._event_emulator = event_emulator
        self.COLOUR_WHITE = 'White colour'
        self.COLOUR_LIGHT = 'Light colour'
        self.COLOUR_DARK = 'Dark colour'
        self._print_value = 0
        self._print_values = {}

    def initialise_display(self, wrapper):
        print("Initialising PC System Display")
        self.wrapper = wrapper

    def screen_size(self):
        return ((1024,768))

    def load_full_screen_image(self, image_path):
        return PygameImage(image_path, image_path, 1, 1)

    def load_image(self, image_path):
        if not os.path.isfile(image_path):
            raise ViewerExitException(104, f'File {image_path} not found')
        return image_path

    def prepare_screen(self):
        self._print_value = 0

    def scale_image(self, image, size):
        return image

    def show_full_screen_image(self, image):
        print(f"Showing image on PC: {image.image_path}")

    def show_image(self, image, position):
        print(f"Showing image on PC: {image} at {position}")

    def flip(self):
        print('flip')
        print('')

    def get_events(self):
        return self._event_emulator.get_events()

    def tick(self, v):
        time.sleep(1)

    def draw_rectangle(self, colour, position):
        pass

    def print_text(self, s:str):
        i = self._print_value
        if i not in self._print_values or self._print_values[i] != s:
            self._print_values[i] = s
            print(f'Status {i}: {s}')
        self._print_value += 1

    def draw_text(self, text, colour, position, font=0):
        print(f'Draw text >>>{text}<<< in {colour} at {position} size {font}')

    def render_text(self, text):
        return text

    def draw_rendered_text(self,
                           rendered_text:str,
                           position:tuple[float, float]):
        print(f'Draw text >>>{rendered_text}<<< in colour at {position} size font')