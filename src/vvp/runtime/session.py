
from datetime import datetime



class VoiceSession:


    def __init__(
        self,
        project_id
    ):

        self.project_id = project_id

        self.started = datetime.now()

        self.active = False



    def start(self):

        self.active = True

        print(
            f"Voice session started: {self.project_id}"
        )



    def stop(self):

        self.active = False

        print(
            "Voice session stopped"
        )