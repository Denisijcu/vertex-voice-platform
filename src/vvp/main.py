from vvp.core.platform import VertexVoicePlatform
from vvp.utils.banner import show_banner
from vvp.core.event import Event

from vvp.plugins.examples.vertex_crm import VertexCRMPlugin
from vvp.providers.voice.xai import XAIRealtimeProvider

def main():

    show_banner()

    provider = XAIRealtimeProvider()


    platform = VertexVoicePlatform()

    platform.start()

    platform.plugins.install(
    VertexCRMPlugin()
)


    print(
        platform.plugins.available()
    )

    def test_event(event):

        print(
            "EVENT RECEIVED:",
            event.name,
            event.data
        )



    platform.events.subscribe(
            "voice.started",
            test_event
        )
    
    platform.providers.register(
    provider
)


    print(
        platform.providers.list()
    )



    platform.events.publish(

            Event(

                name="voice.started",

                data={
                    "project":"vertex-crm"
                }

            )

        )

    print(
        platform.info()
    )

    platform.stop()


if __name__ == "__main__":

    main()