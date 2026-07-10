from vvp.runtime.agent import VoiceAgent



class ProjectRuntime:


    def __init__(self, context):

        self.context = context

        self.running = False

        self.agent = None



    def start(self):

        print(
            f"Starting project: "
            f"{self.context.config.name}"
        )

        self.running = True



    def attach_agent(self, agent):

        self.agent = agent



    def stop(self):

        print(
            f"Stopping project: "
            f"{self.context.config.name}"
        )

        self.running = False