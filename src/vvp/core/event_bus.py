from collections import defaultdict
from typing import Callable

from vvp.core.event import Event



class EventBus:


    def __init__(self):

        self.listeners = defaultdict(list)



    def subscribe(
        self,
        event_name: str,
        handler: Callable
    ):

        self.listeners[event_name].append(
            handler
        )



    def publish(
        self,
        event: Event
    ):

        handlers = self.listeners.get(
            event.name,
            []
        )


        for handler in handlers:

            handler(event)



    def clear(self):

        self.listeners.clear()