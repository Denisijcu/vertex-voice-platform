from vvp.core.version import VERSION, CODENAME



def show_banner():

    print("""

====================================================

        Vertex Voice Platform

        Version: {version}
        Release: {codename}

        Vertex Coders

====================================================

""".format(
        version=VERSION,
        codename=CODENAME
    ))