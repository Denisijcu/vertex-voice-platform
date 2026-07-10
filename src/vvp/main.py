from vvp.core.platform import VertexVoicePlatform
from vvp.utils.banner import show_banner
from vvp.core.event import Event

from vvp.plugins.examples.vertex_crm import VertexCRMPlugin


def main():

    show_banner()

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