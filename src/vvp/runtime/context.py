
from dataclasses import dataclass


@dataclass
class AgentContext:

    project_id: str

    prompt: str

    capabilities: list[str]