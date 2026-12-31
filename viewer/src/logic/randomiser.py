import random

class Randomiser:
    def choices(self, choices, weights) -> int:
        return random.choices(
            choices,
            weights=weights,
            k=1)[0]

    def random(self, range:int) -> int:
        return random.randrange(0, range)