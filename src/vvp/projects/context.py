
from dataclasses import dataclass

from vvp.config.projects import ProjectConfig



@dataclass
class ProjectContext:


    config: ProjectConfig


    plugin = None


    providers: dict = None


    def __post_init__(self):

        if self.providers is None:

            self.providers = {}