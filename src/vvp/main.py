from vvp.core.platform import VertexVoicePlatform
from vvp.utils.banner import show_banner
from vvp.config.projects import ProjectConfig


def main():

    show_banner()

    platform = VertexVoicePlatform()

    platform.start()

    platform.projects.register(

    ProjectConfig(

        project_id="vertex-crm",

        name="Vertex CRM",

        description="Voice CRM Assistant",

        prompt="""
        You are a professional CRM voice assistant.
        """,

        capabilities=[
            "voice",
            "text",
            "knowledge"
        ]

    )

)


    project = platform.projects.get(
        "vertex-crm"
    )


    print(project)

    print(
        platform.info()
    )

    platform.stop()



if __name__ == "__main__":

    main()