from classes.room.base_room import BaseRoom


class SimpleRoom(BaseRoom):
    def __init__(self, size:float, num_of_beda: int) -> None:
        super().__init__(size, num_of_beda)
