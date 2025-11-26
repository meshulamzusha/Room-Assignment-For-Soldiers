from classes.dorm.base_dorm import BaseDorm
from classes.soldier import Soldier


class AssignByDistance:
    @staticmethod
    def assign(soldiers: list[Soldier], dorms: list[BaseDorm]) -> list[dict]:
        assignments = []

        orded_by_distance = sorted(soldiers, key=lambda item: item.distanc_from_base)
        total_available_beds = sum(dorm.available_beds for dorm in dorms)



        while total_available_beds > 0:
            for soldier in orded_by_distance:
                for dorm in dorms:
                    for room in dorm.rooms:
                        if room.available_beds > 0:
                            assign = {"soldier": soldier.first_name + soldier.last_name, "is assigned": True, "dorm": dorm.name, "room number": room.room_id}
                            total_available_beds -= 1
                            dorm.occupied_beds += 1
                            dorm.available_beds -= 1
                            room.available_beds -= 1
                            room.tenants.append(soldier)
                            assignments.append(assign)

        return assignments










