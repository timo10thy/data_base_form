from enum import Enum


class Gender(str, Enum):
    male= "M"
    female= "F"

class Role(str, Enum):
    ADMIN = "ADMIN"
    USER = "USER"
