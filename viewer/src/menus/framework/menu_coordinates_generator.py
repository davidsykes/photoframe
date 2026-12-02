from viewer.src.menus.framework.ui_constants import UIConstants


class MenuCoordinatesGenerator:
    def wide(self, y:float) -> tuple[float, float, float, float]:
        return (UIConstants.LONG_BUTTON_LEFT,
                y,
                UIConstants.LONG_BUTTON_WIDTH,
                UIConstants.BUTTON_HEIGHT
        )
    def button(self, x:float, y:float) -> tuple[float, float, float, float]:
        return (x,
                y,
                UIConstants.BUTTON_WIDTH,
                UIConstants.BUTTON_HEIGHT
        )