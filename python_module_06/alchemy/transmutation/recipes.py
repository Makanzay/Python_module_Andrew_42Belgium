from ..elements import create_air
from alchemy.potions import strength_potion
from elements import create_fire

list_functions: list = [create_air, strength_potion, create_fire]


def lead_to_gold() -> str:
    return (
        f"Recipe transmuting Lead to Gold: "
        f"brew '{create_air()}' "
        f"and '{strength_potion()}' "
        f"mixed with '{create_fire()}'"
    )
