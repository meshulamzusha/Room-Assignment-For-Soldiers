class BaseDorm:
    def __init__(self, num_rooms: int, beds_per_room: int, name: str) -> None:
        self.rooms = []
        self.num_rooms = num_rooms
        self.beds_per_room = beds_per_room
        self.total_beds = self.num_rooms * self.beds_per_room
        self._occupied_beds = 0
        self._available_beds = self.total_beds - self._occupied_beds
        self.name = name


    @property
    def occupied_beds(self) -> int:
        return self._occupied_beds


    @occupied_beds.setter
    def occupied_beds(self, amount) -> None:
        if self.total_beds >= (self._occupied_beds + amount) >= 0:
            self._occupied_beds += amount


    @property
    def available_beds(self) -> int:
        return self._available_beds


    @available_beds.setter
    def available_beds(self, amount) -> None:
        if self.total_beds > (self._available_beds + amount) >= 0:
            self._available_beds += amount


    def get_available_rooms(self) -> int:
        available_rooms = 0

        for room in self.rooms:
            if room.available_beds > 0:
                available_rooms += 1

        return  available_rooms
