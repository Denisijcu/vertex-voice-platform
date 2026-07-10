
from vvp.plugins.plugin import Plugin



class VertexCRMPlugin(Plugin):


    name = "vertex-crm"



    def initialize(self):

        print(
            "Vertex CRM Plugin initialized"
        )



    def shutdown(self):

        print(
            "Vertex CRM Plugin stopped"
        )