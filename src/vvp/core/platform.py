from vvp.core.lifecycle import LifecycleState
from vvp.core.version import VERSION, CODENAME

from vvp.core.container import Container
from vvp.core.registry import Registry
from vvp.config.projects import ProjectRegistry
from vvp.core.event_bus import EventBus
from vvp.plugins.manager import PluginManager
from vvp.providers.manager import ProviderManager
from vvp.projects.manager import ProjectManager


class VertexVoicePlatform:


    def __init__(self):

        self.state = LifecycleState.CREATED

        self.container = Container()

        self.registry = Registry()
        self.projects = ProjectRegistry()
        self.events = EventBus()
        self.plugins = PluginManager()
        self.providers = ProviderManager()
        self.project_manager = None

    def start(self):

        print(
            "Starting Vertex Voice Platform..."
        )


        self.project_manager = ProjectManager(

            self.projects,

            self.plugins,

            self.providers

        )


        self.state = LifecycleState.RUNNING



    def stop(self):

        print(
            "Stopping Vertex Voice Platform..."
        )


        self.state = LifecycleState.STOPPED



    def info(self):

        return {

            "name":
            "Vertex Voice Platform",

            "version":
            VERSION,

            "codename":
            CODENAME,

            "state":
            self.state.value

        }