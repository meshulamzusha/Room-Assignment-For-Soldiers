from classes.soldier import Soldier

class BaseRoom:
    def __init__(self, size: float, num_of_beds: int, room_id: int) -> None:
        self.size = size
        self.num_of_beds = num_of_beds
        self.tenants = []
        self.room_id


    def get_tenants(self) -> list[Soldier]:
        return self.tenants



