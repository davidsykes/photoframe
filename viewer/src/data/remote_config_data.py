class RemoteConfigData:
    def __init__(self,
                 version:str,
                 photo_folders:list[str],
                 photo_types:list[str]):
        self.version = version
        self.photo_folders = photo_folders
        self.photo_types = photo_types