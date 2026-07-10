
from abc import ABC, abstractmethod


class Provider(ABC):


    name: str


    @abstractmethod
    def initialize(self):

        pass


    @abstractmethod
    def shutdown(self):

        pass