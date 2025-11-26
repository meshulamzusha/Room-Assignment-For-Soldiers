from classes.soldier import Soldier

class BaseRoom:
    def __init__(self, size: float, num_of_beds: int, room_id: int) -> None:
        self.size = size
        self.num_of_beds = num_of_beds
        self.tenants = []
        self.room_id = room_id
        self._available_beds = self.num_of_beds - len(self.tenants)


    def get_tenants(self) -> list[Soldier]:
        return self.tenants


    @property
    def available_beds(self) -> int:
        return self._available_beds


    @available_beds.setter
    def available_beds(self, amount) -> None:
        if self.num_of_beds >= (self._available_beds + amount) >= 0:
            self._available_beds += amount



