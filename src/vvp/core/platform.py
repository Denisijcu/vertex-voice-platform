from vvp.core.lifecycle import LifecycleState
from vvp.core.version import VERSION, CODENAME


class VertexVoicePlatform:


    def __init__(self):

        self.state = LifecycleState.CREATED



    def start(self):

        print("Starting Vertex Voice Platform...")

        self.state = LifecycleState.RUNNING



    def stop(self):

        print("Stopping Vertex Voice Platform...")

        self.state = LifecycleState.STOPPED



    def info(self):

        return {

            "name": "Vertex Voice Platform",

            "version": VERSION,

            "codename": CODENAME,

            "state": self.state.value

        }