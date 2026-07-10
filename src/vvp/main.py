from vvp.core.platform import VertexVoicePlatform
from vvp.utils.banner import show_banner



def main():

    show_banner()


    platform = VertexVoicePlatform()


    platform.start()


    print(
        platform.info()
    )


    platform.stop()



if __name__ == "__main__":

    main()