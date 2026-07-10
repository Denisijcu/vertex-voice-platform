
from vvp.runtime.session import VoiceSession
from vvp.runtime.context import AgentContext



class VoiceAgent:


    def __init__(
        self,
        project,
        provider
    ):

        self.project = project

        self.provider = provider

        self.session = VoiceSession(
            project.project_id
        )


        self.context = AgentContext(

            project_id=project.project_id,

            prompt=project.prompt,

            capabilities=project.capabilities

        )



    async def start(self):

        print(
            "Starting Voice Agent"
        )


        await self.provider.initialize()


        self.session.start()



    async def stop(self):

        self.session.stop()


        await self.provider.shutdown()



    async def say(
        self,
        text
    ):

        return await self.provider.speak(
            text
        )