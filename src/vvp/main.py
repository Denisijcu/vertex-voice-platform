from vvp.core.platform import VertexVoicePlatform
from vvp.utils.banner import show_banner



def main():

    show_banner()


    platform = VertexVoicePlatform()


    platform.start()

    platform.container.register(
    "test",
    "Hello VVP"
)


    print(
        platform.container.resolve("test")
    )


    print(
        platform.info()
    )


    platform.stop()



if __name__ == "__main__":

    main()