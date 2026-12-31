from common.src.system_operations import SystemOperations
from viewer.src.data.photo_set import PhotoSet
from viewer.src.photos.loading_photo_sets.photo_set_date_retriever import PhotoSetDateRetriever
from viewer.src.photos.loading_photo_sets.photo_set_loader import PhotoSetLoader


class PhotoSetsLoader:
    def __init__(self,
                 system_operations:SystemOperations,
                 photo_set_loader:PhotoSetLoader,
                 photo_set_date_retriever:PhotoSetDateRetriever):
        self._system_operations = system_operations
        self._photo_set_loader = photo_set_loader
        self._photo_set_date_retriever = photo_set_date_retriever

    def load_photo_sets(self,
                        remote_config_data,
                        photo_sets_path) -> list[PhotoSet]:
        photo_set_folders = self._system_operations.listdir(photo_sets_path)
        photo_sets:list[PhotoSet] = []
        for photo_set in photo_set_folders:
            photo_set_path = photo_sets_path / photo_set
            photo_set_date = self._photo_set_date_retriever.get_photo_set_date(
                photo_set,
                remote_config_data.photo_folders)
            photo_set = self._photo_set_loader.load_photo_set(
                photo_set_path,
                photo_set_date
            )
            photo_sets.append(photo_set)
        return photo_sets
