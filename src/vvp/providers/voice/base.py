
from abc import ABC, abstractmethod



class VoiceProvider(ABC):


    name: str


    @abstractmethod
    async def listen(self):

        pass



    @abstractmethod
    async def respond(self, text):

        pass



    @abstractmethod
    async def speak(self, text):

        pass