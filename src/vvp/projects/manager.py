
from vvp.projects.context import ProjectContext
from vvp.projects.runtime import ProjectRuntime



class ProjectManager:


    def __init__(
        self,
        project_registry,
        plugin_manager,
        provider_manager
    ):

        self.registry = project_registry

        self.plugins = plugin_manager

        self.providers = provider_manager

        self.running = {}



    def start(
        self,
        project_id
    ):


        config = self.registry.get(
            project_id
        )


        if not config:

            raise Exception(
                f"Project {project_id} not found"
            )


        context = ProjectContext(
            config
        )


        runtime = ProjectRuntime(
            context
        )


        runtime.start()


        self.running[
            project_id
        ] = runtime


        return runtime



    def stop(
        self,
        project_id
    ):


        runtime = self.running.get(
            project_id
        )


        if runtime:

            runtime.stop()

            del self.running[
                project_id
            ]