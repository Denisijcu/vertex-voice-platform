
from vvp.projects.context import ProjectContext



class ProjectRuntime:


    def __init__(
        self,
        context: ProjectContext
    ):

        self.context = context

        self.running = False



    def start(self):

        print(
            f"Starting project: "
            f"{self.context.config.name}"
        )


        self.running = True



    def stop(self):

        print(
            f"Stopping project: "
            f"{self.context.config.name}"
        )


        self.running = False