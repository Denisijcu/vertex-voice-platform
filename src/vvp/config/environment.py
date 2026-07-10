import os


class Environment:


    @staticmethod
    def get(
        key: str,
        default=None
    ):

        return os.getenv(
            key,
            default
        )


    @staticmethod
    def require(
        key: str
    ):

        value = os.getenv(key)


        if not value:

            raise RuntimeError(
                f"Missing environment variable: {key}"
            )


        return value