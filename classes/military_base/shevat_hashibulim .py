from classes.dorm.shevat_hashibolim_dorm import ShevatHashibolimDorm
from classes.military_base.base_military_base_class import BaseMilitaryBase


class ShevatHashibolim(BaseMilitaryBase):
    def __init__(self) -> None:
        super().__init__()
        self.dorm_a = ShevatHashibolimDorm()
        self.dorm_b = ShevatHashibolimDorm()