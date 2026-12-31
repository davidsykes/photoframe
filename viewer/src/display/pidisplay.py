from common.src.system_operations import SystemOperations
import pygame # pyright: ignore[reportMissingImports]
from viewer.src.display.display_protocol import DisplayProtocol
from viewer.src.display.display_wrapper import DisplayWrapper
from viewer.src.display.pygame_image import PygameImage
from viewer.src.menus.framework.ui_constants import UIConstants
from viewer.src.data.uievent import UIEvent, UIEventType
from viewer.src.status.application_status import ApplicationStatus
from viewer.src.viewer_exit_exception import ViewerExitException

class PiSystemDisplay(DisplayProtocol):
    def __init__(self, system_operations:SystemOperations, status_updater:ApplicationStatus, hide_mouse:bool):
        self.system_operations = system_operations
        self._status_updater = status_updater
        self._hide_mouse = hide_mouse
        self.event_count = 0
        self._clock = pygame.time.Clock() # type: ignore
        self.COLOUR_WHITE = (255,255,255)
        self.COLOUR_LIGHT = (170,170,170)
        self.COLOUR_DARK = (70,70,70)

    def initialise_display(self, wrapper:DisplayWrapper):
        print("Initialising Pi System Display.")
        pygame.init() # type: ignore
        print('Desktop sizes:', pygame.display.get_desktop_sizes()) # type: ignore
        self.screen = pygame.display.set_mode( # type: ignore
            (0,0), pygame.FULLSCREEN)
        self._screen_size = self.screen_size()
        pygame.display.set_caption("Pi System Display")
        self.my_font = pygame.font.SysFont('Comic Sans MS', 30)
        self.my_font2 = pygame.font.SysFont('Comic Sans MS', 72)
        if self._hide_mouse is True:
            pygame.mouse.set_visible(False)
        self.wrapper = wrapper

    def screen_size(self) -> tuple[int,int]:
        return self.screen.get_size() # type: ignore

    def load_full_screen_image(self, image_path:str):
        self._status_updater.update_status('Current image', image_path)
        image = self.load_image(image_path)
        image = image.convert()
        iw, ih = image.get_size()
        sw, sh = self.screen_size()

        scale = min(
            sw / iw,
            sh / ih
        )

        new_size = (
            int(iw * scale),
            int(ih * scale)
        )

        image = pygame.transform.smoothscale(image, new_size)

        x = (sw - new_size[0]) // 2
        y = (sh - new_size[1]) // 2

        return PygameImage(image_path, image, x, y)

    def load_image(self, image_path):
        try:
            image = pygame.image.load(image_path)
            return image.convert()
        except pygame.error as e:
            err = f'Unable to load image {image_path}: {e}'
            raise RuntimeError(err)

    def prepare_screen(self):
        self.screen.fill((0, 0, 0))
        self._print_y = 0

    def scale_image(self, image, size):
        iw, ih = image.get_size()
        sw, sh = size[0], size[1]

        scale = min(
            sw / iw,
            sh / ih
        )

        new_size = (
            int(iw * scale),
            int(ih * scale)
        )

        image = pygame.transform.smoothscale(image, new_size)
        return image

    def show_full_screen_image(self, image):
        self.screen.blit(image.image, (image.x, image.y))
        self._status_updater.update_status('Current image', image.image_path)

    def show_image(self, image, position):
        self.screen.blit(image, position)

    def flip(self) -> None:
        pygame.display.flip() # type: ignore

    def tick(self, v):
        self._clock.tick(v)

    def get_events(self):
        events = []
        for event in pygame.event.get():
            self.event_count += 1
            if event.type == pygame.QUIT:
                raise ViewerExitException(100, "Quit event received")
            elif event.type == pygame.KEYDOWN:
                ctrl_c = (
                    event.key == pygame.K_c
                    and (event.mod & pygame.KMOD_CTRL)
                    )
                if event.key in (pygame.K_ESCAPE, pygame.K_q) or ctrl_c:
                    if event.key == pygame.K_c:
                        raise ViewerExitException(101, "Control-C event received")
                    raise ViewerExitException(100, f"Quit event {event.key} received")
            elif event.type == pygame.MOUSEBUTTONDOWN:
                x = event.pos[0] * 100 / self._screen_size[0]
                y = event.pos[1] * 100 / self._screen_size[1]
                events.append(UIEvent(
                    UIEventType.MOUSE_DOWN,
                    x,
                    y
                ))
            elif event.type in [
                pygame.MOUSEMOTION,
                pygame.WINDOWSHOWN,
                pygame.WINDOWMOVED,
                pygame.WINDOWHIDDEN,
                pygame.WINDOWEXPOSED,
                pygame.AUDIODEVICEADDED,
                pygame.WINDOWSIZECHANGED,
                pygame.WINDOWRESIZED,
                pygame.VIDEORESIZE,
                pygame.VIDEOEXPOSE,
                pygame.WINDOWENTER,
                pygame.WINDOWFOCUSGAINED,
                pygame.ACTIVEEVENT,
                pygame.MOUSEBUTTONUP,
                pygame.MOUSEWHEEL,
            ]:
                pass
            elif event.type in [
                pygame.WINDOWLEAVE,
                pygame.K_UNKNOWN
            ]:
                self.system_operations.log(f"Pygame Event: {event}")
            else:
                self.system_operations.log(f"Unrecognised Pygame Event: {event}")
        return events

    def draw_rectangle(self, colour, position):
        x = position[0] * self._screen_size[0] / 100
        y = position[1] * self._screen_size[1] / 100
        w = position[2] * self._screen_size[0] / 100
        h = position[3] * self._screen_size[1] / 100
        rect = pygame.Rect(x,y,w,h)

        pygame.draw.rect(self.screen, colour, rect, border_radius=UIConstants.CORNER_RADIUS)

    def print_text(self, message):
        text_surface = self.my_font.render(message,
                                           True,
                                           (255, 255, 255))
        self.screen.blit(text_surface, (8, self._print_y))
        self._print_y += 20

    def draw_text(self, text, colour, position, font=0):
        rendered_text = self.render_text(text)
        self.draw_rendered_text(rendered_text, position)

    def render_text(self,
                    text,
                    colour = None):
        if colour is None:
            colour = self.COLOUR_WHITE
        rendered_text = self.my_font.render(text, True, colour)
        return rendered_text

    def draw_rendered_text(self,
                           rendered_text:str,
                           position:tuple[float, float]):
        scaled_position = (position[0] * self._screen_size[0] / 100,
                           position[1] * self._screen_size[1] / 100)
        self.screen.blit(rendered_text, scaled_position)
