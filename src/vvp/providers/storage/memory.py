
from vvp.providers.storage.base import StorageProvider



class MemoryStorage(
    StorageProvider
):


    name = "memory"



    def __init__(self):

        self.data = {}



    def save(
        self,
        key,
        value
    ):

        self.data[key] = value



    def get(
        self,
        key
    ):

        return self.data.get(key)