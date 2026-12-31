from __future__ import annotations
from typing import TYPE_CHECKING

from ..data.constants import LevelName
from ..rule_utils import *

if TYPE_CHECKING:
    from ..world import DKCRWorld

key_levels = [LevelName.SUNSET_SHORE, LevelName.BLOWHOLE_BOUND, LevelName.DAMP_DUNGEON, LevelName.MOLE_PATROL,
              LevelName.SPRINGY_SPORES, LevelName.PRECARIOUS_PLATEAU, LevelName.HANDY_HAZARDS, LevelName.SMOKEY_PEAK]

def create_location_rules(dkcr_world: DKCRWorld):
    locations = dkcr_world.get_locations()
    for location in locations:
        if location.name == "Jungle Cleared (Mirror)":
            dkcr_world.set_rule(location, can_clear_jungle & has_mirror_mode)
        elif location.name == "Beach Cleared (Mirror)":
            dkcr_world.set_rule(location, can_clear_beach & has_mirror_mode)
        elif location.name == "Ruins Cleared (Mirror)":
            dkcr_world.set_rule(location, can_clear_ruins & has_mirror_mode)
        elif location.name == "Cave Cleared (Mirror)":
            dkcr_world.set_rule(location, can_clear_cave & has_mirror_mode)
        elif location.name == "Forest Cleared (Mirror)":
            dkcr_world.set_rule(location, can_clear_forest & has_mirror_mode)
        elif location.name == "Cliff Cleared (Mirror)":
            dkcr_world.set_rule(location, can_clear_cliff & has_mirror_mode)
        elif location.name == "Factory Cleared (Mirror)":
            dkcr_world.set_rule(location, can_clear_factory & has_mirror_mode)
        elif location.name == "Volcano Cleared (Mirror)":
            dkcr_world.set_rule(location, can_clear_volcano & has_mirror_mode)
        elif "(Mirror)" in location.name:
            dkcr_world.set_rule(location, has_mirror_mode)
        elif location.name == "Jungle Cleared" or "Jungle Cleared (Time Attack)" in location.name:
            dkcr_world.set_rule(location, can_clear_jungle)
        elif location.name == "Jungle Kong Bundle":
            dkcr_world.set_rule(location, has_jungle_key)
        elif location.name == "Jungle Puzzle Bundle":
            dkcr_world.set_rule(location, can_get_jungle_puzzle)
        elif location.name == "Beach Cleared" or "Beach Cleared (Time Attack)" in location.name:
            dkcr_world.set_rule(location, can_clear_beach)
        elif location.name == "Beach Kong Bundle":
            dkcr_world.set_rule(location, has_beach_key)
        elif location.name == "Beach Puzzle Bundle":
            dkcr_world.set_rule(location, can_get_beach_puzzle)
        elif location.name == "Ruins Cleared" or "Ruins Cleared (Time Attack)" in location.name:
            dkcr_world.set_rule(location, can_clear_ruins)
        elif location.name == "Ruins Kong Bundle":
            dkcr_world.set_rule(location, has_ruins_key)
        elif location.name == "Ruins Puzzle Bundle":
            dkcr_world.set_rule(location, can_get_ruins_puzzle)
        elif location.name == "Cave Cleared" or "Cave Cleared (Time Attack)" in location.name:
            dkcr_world.set_rule(location, can_clear_cave)
        elif location.name == "Cave Kong Bundle":
            dkcr_world.set_rule(location, has_cave_key)
        elif location.name == "Cave Puzzle Bundle":
            dkcr_world.set_rule(location, can_get_cave_puzzle)
        elif location.name == "Forest Cleared" or "Forest Cleared (Time Attack)" in location.name:
            dkcr_world.set_rule(location, can_clear_forest)
        elif location.name == "Forest Kong Bundle":
            dkcr_world.set_rule(location, has_forest_key)
        elif location.name == "Forest Puzzle Bundle":
            dkcr_world.set_rule(location, can_get_forest_puzzle)
        elif location.name == "Cliff Cleared" or "Cliff Cleared (Time Attack)" in location.name:
            dkcr_world.set_rule(location, can_clear_cliff)
        elif location.name == "Cliff Kong Bundle":
            dkcr_world.set_rule(location, has_cliff_key)
        elif location.name == "Cliff Puzzle Bundle":
            dkcr_world.set_rule(location, can_get_cliff_puzzle)
        elif location.name == "Factory Cleared" or "Factory Cleared (Time Attack)" in location.name:
            dkcr_world.set_rule(location, can_clear_factory)
        elif location.name == "Factory Kong Bundle":
            dkcr_world.set_rule(location, has_factory_key)
        elif location.name == "Factory Puzzle Bundle":
            dkcr_world.set_rule(location, can_get_factory_puzzle)
        elif location.name == "Volcano Cleared" or "Volcano Cleared (Time Attack)" in location.name:
            dkcr_world.set_rule(location, can_clear_volcano)
        elif location.name == "Volcano Kong Bundle":
            dkcr_world.set_rule(location, has_volcano_key)
        elif location.name == "Volcano Puzzle Bundle":
            dkcr_world.set_rule(location, can_get_volcano_puzzle)