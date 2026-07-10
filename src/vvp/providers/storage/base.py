
from abc import ABC, abstractmethod



class StorageProvider(ABC):


    name: str


    @abstractmethod
    def save(
        self,
        key,
        value
    ):

        pass



    @abstractmethod
    def get(
        self,
        key
    ):

        pass