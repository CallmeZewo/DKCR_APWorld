from rule_builder.field_resolvers import FromOption
from rule_builder.options import OptionFilter
from rule_builder.rules import Has, CanReachRegion
from .key_rules import (has_jungle_key, has_beach_key, has_ruins_key, has_cave_key, has_forest_key, has_cliff_key,
                        has_factory_key, has_volcano_key)
from .boss_rules import beaten_boss_volcano
from ..data.constants import ItemName
from ..option_utils.options import *


def smog_blocks_factory():
    return Has("Cleared smog", options=[OptionFilter(SmogClear, 1, operator= "eq")], filtered_resolution=True)

def can_enter_golden_temple():
    return beaten_boss_volcano & Has(ItemName.RARE_ORB.value, count=FromOption(RareOrbs))

can_clear_jungle = (has_jungle_key &
                    CanReachRegion("Mugly's Mound") &
                    CanReachRegion("Platform Panic", options=[OptionFilter(KLevel, 1, operator= "eq")], filtered_resolution=True))
can_get_jungle_puzzle = (has_jungle_key &
                         CanReachRegion("Platform Panic", options=[OptionFilter(KLevel, 1, operator= "eq")], filtered_resolution=True))
can_clear_beach = (has_beach_key &
                    CanReachRegion("Pinchin' Pirates") &
                    CanReachRegion("Tumblin' Temple", options=[OptionFilter(KLevel, 1, operator= "eq")], filtered_resolution=True))
can_get_beach_puzzle = (has_beach_key &
                        CanReachRegion("Tumblin' Temple", options=[OptionFilter(KLevel, 1, operator= "eq")], filtered_resolution=True))
can_clear_ruins = (has_ruins_key &
                    CanReachRegion("Ruined Roost") &
                    CanReachRegion("Shifty Smashers", options=[OptionFilter(KLevel, 1, operator= "eq")], filtered_resolution=True))
can_get_ruins_puzzle = (has_ruins_key &
                        CanReachRegion("Shifty Smashers", options=[OptionFilter(KLevel, 1, operator= "eq")], filtered_resolution=True))
can_clear_cave = (has_cave_key &
                    CanReachRegion("The Mole Train") &
                    CanReachRegion("Jagged Jewels", options=[OptionFilter(KLevel, 1, operator= "eq")], filtered_resolution=True))
can_get_cave_puzzle = (has_cave_key &
                       CanReachRegion("Jagged Jewels", options=[OptionFilter(KLevel, 1, operator= "eq")], filtered_resolution=True))
can_clear_forest = (has_forest_key &
                    CanReachRegion("Mangoruby Run") &
                    CanReachRegion("Blast 'n' Bounce", options=[OptionFilter(KLevel, 1, operator= "eq")], filtered_resolution=True))
can_get_forest_puzzle = (has_forest_key &
                         CanReachRegion("Blast 'n' Bounce", options=[OptionFilter(KLevel, 1, operator= "eq")], filtered_resolution=True))
can_clear_cliff = (has_cliff_key &
                    CanReachRegion("Thugly's Highrise") &
                    CanReachRegion("Perilous Passage", options=[OptionFilter(KLevel, 1, operator= "eq")], filtered_resolution=True))
can_get_cliff_puzzle = (has_cliff_key &
                        CanReachRegion("Perilous Passage", options=[OptionFilter(KLevel, 1, operator= "eq")], filtered_resolution=True))
can_clear_factory = (has_factory_key &
                    CanReachRegion("Feather Fiend") &
                    CanReachRegion("Treacherous Track", options=[OptionFilter(KLevel, 1, operator= "eq")], filtered_resolution=True))
can_get_factory_puzzle = (has_factory_key &
                          CanReachRegion("Treacherous Track", options=[OptionFilter(KLevel, 1, operator= "eq")], filtered_resolution=True))
can_clear_volcano = (has_volcano_key &
                    CanReachRegion("Tiki Tong Terror") &
                    CanReachRegion("Five Monkey Trial", options=[OptionFilter(KLevel, 1, operator= "eq")], filtered_resolution=True))
can_get_volcano_puzzle = (has_volcano_key &
                          CanReachRegion("Five Monkey Trial", options=[OptionFilter(KLevel, 1, operator= "eq")], filtered_resolution=True))