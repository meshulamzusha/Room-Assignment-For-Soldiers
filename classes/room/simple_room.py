from classes.room.base_room import BaseRoom


class SimpleRoom(BaseRoom):
    def __init__(self, size:float, num_of_beds: int, room_id: int) -> None:
        super().__init__(size, num_of_beds, room_id)
