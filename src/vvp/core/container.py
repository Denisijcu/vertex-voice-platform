
from typing import Any


class Container:


    def __init__(self):

        self._services = {}



    def register(
        self,
        name: str,
        service: Any
    ):

        self._services[name] = service



    def resolve(
        self,
        name: str
    ):

        if name not in self._services:

            raise KeyError(
                f"Service '{name}' not found"
            )


        return self._services[name]



    def has(
        self,
        name: str
    ) -> bool:

        return name in self._services



    def clear(self):

        self._services.clear()