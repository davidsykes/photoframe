class PhotoSet:
    def __init__(self,
                 name:str,
                 images:list[str],
                 random_weighting:int):
        self.name = name
        self.images = images
        self.random_weighting = random_weighting