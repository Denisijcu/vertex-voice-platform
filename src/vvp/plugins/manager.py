
from vvp.plugins.registry import PluginRegistry



class PluginManager:


    def __init__(self):

        self.registry = PluginRegistry()



    def install(
        self,
        plugin
    ):

        print(
            f"Installing plugin: {plugin.name}"
        )


        self.registry.register(
            plugin
        )


        plugin.initialize()



    def remove(
        self,
        name
    ):

        plugin = self.registry.get(
            name
        )


        if plugin:

            plugin.shutdown()



    def available(self):

        return self.registry.list()