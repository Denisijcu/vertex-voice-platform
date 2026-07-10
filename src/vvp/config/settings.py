from vvp.config.environment import Environment



class Settings:


    APP_NAME = Environment.get(
        "VVP_APP_NAME",
        "Vertex Voice Platform"
    )


    VERSION = Environment.get(
        "VVP_VERSION",
        "0.1.0"
    )


    ENVIRONMENT = Environment.get(
        "VVP_ENV",
        "development"
    )


    DEBUG = Environment.get(
        "VVP_DEBUG",
        "false"
    ).lower() == "true"