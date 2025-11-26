class BaseDorm:
    def __init__(self, num_rooms: int, beds_per_room: int) -> None:
        self.rooms = []
        self.num_rooms = num_rooms
        self.beds_per_room = beds_per_room
        self.total_beds = self.num_rooms * self.beds_per_room
        self._occupied_beds = 0


    @property
    def occupied_beds(self) -> int:
        return self._occupied_beds


    @occupied_beds.setter
    def occupied_beds(self, amount) -> None:
        if self.total_beds > (self._occupied_beds + amount) > 0:
            self._occupied_beds += amount
