
from abc import ABC, abstractmethod



class Plugin(ABC):


    name: str


    @abstractmethod
    def initialize(self):

        pass



    @abstractmethod
    def shutdown(self):

        pass