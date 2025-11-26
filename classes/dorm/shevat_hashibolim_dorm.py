from classes.dorm.base_dorm import BaseDorm
from classes.room.simple_room import SimpleRoom


class ShevatHashibolimDorm(BaseDorm):
    def __init__(self) -> None:
        super().__init__(10, 8)
        for i in range(self.num_rooms):
            room = SimpleRoom(20.00, 8, i)
            self.rooms.append(room)