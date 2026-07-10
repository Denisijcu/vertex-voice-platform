
class Registry:


    def __init__(self):

        self._items = {}



    def register(
        self,
        category: str,
        name: str,
        item
    ):


        if category not in self._items:

            self._items[category] = {}


        self._items[category][name] = item



    def get(
        self,
        category: str,
        name: str
    ):


        return (
            self._items
            .get(category, {})
            .get(name)
        )



    def list(
        self,
        category: str
    ):


        return list(
            self._items
            .get(category, {})
            .keys()
        )