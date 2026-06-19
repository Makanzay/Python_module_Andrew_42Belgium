#!/usr/bin/env python3

from .elements import create_air

from .potions import strength_potion
from .potions import healing_potion as heal

from .transmutation import lead_to_gold

list_of_elements: list = [create_air()]
list_of_potion: list = [heal(), strength_potion()]
list_of_transmutation: list = [lead_to_gold]
