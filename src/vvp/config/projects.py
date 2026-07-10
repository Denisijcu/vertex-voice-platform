from dataclasses import dataclass, field



@dataclass
class ProjectConfig:


    project_id: str

    name: str

    description: str = ""

    prompt: str = ""

    capabilities: list[str] = field(
        default_factory=list
    )



class ProjectRegistry:


    def __init__(self):

        self.projects = {}



    def register(
        self,
        project: ProjectConfig
    ):

        self.projects[
            project.project_id
        ] = project



    def get(
        self,
        project_id: str
    ):

        return self.projects.get(
            project_id
        )



    def list(self):

        return list(
            self.projects.values()
        )