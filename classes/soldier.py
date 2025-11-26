class Soldier:
    def __init__(self, **soldier_details) -> None:
        self.first_name = soldier_details["first_name"]
        self.last_name = soldier_details["last_name"]
        self.personal_number = soldier_details["personal_number"]
        self.sex = soldier_details["sex"]
        self.city = soldier_details["city"]
        self.distance_from_base = soldier_details["distance_from_base"]
        self.is_assigned = False
        self.dorn = None
        self.room_number = None