from vvp.core.platform import VertexVoicePlatform
from vvp.utils.banner import show_banner

from vvp.core.event import Event

from vvp.plugins.examples.vertex_crm import VertexCRMPlugin
from vvp.providers.voice.xai import XAIRealtimeProvider

from vvp.config.projects import ProjectConfig
from vvp.runtime.agent import VoiceAgent

import asyncio



async def main():

    show_banner()


    # Crear plataforma

    platform = VertexVoicePlatform()



    # Registrar proyecto

    platform.projects.register(

        ProjectConfig(

            project_id="vertex-crm",

            name="Vertex CRM",

            description="AI Voice CRM",

            prompt="You are a CRM assistant",

            capabilities=[

                "voice",

                "crm"

            ]

        )

    )



    # Registrar plugin

    platform.plugins.install(

        VertexCRMPlugin()

    )



    # Registrar provider

    provider = XAIRealtimeProvider()


    platform.providers.register(

        provider

    )



    # Iniciar plataforma

    platform.start()



    print()

    print(
        "Plugins:",
        platform.plugins.available()
    )


    print(
        "Providers:",
        platform.providers.list()
    )



    # Event test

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

                "project": "vertex-crm"

            }

        )

    )



    # Iniciar proyecto

    platform.project_manager.start(

        "vertex-crm"

    )



    # Obtener proyecto

    project = platform.projects.get(

        "vertex-crm"

    )



    # Obtener provider

    voice_provider = platform.providers.get(

        "xai-realtime"

    )



    # Crear agente

    agent = VoiceAgent(

        project,

        voice_provider

    )



    # Iniciar agente

    await agent.start()



    # Prueba de voz

    await agent.say(

        "Welcome to Vertex CRM"

    )



    print()



    print(

        platform.info()

    )



    # Shutdown

    await agent.stop()



    platform.project_manager.stop(

        "vertex-crm"

    )



    platform.stop()





if __name__ == "__main__":

    asyncio.run(main())