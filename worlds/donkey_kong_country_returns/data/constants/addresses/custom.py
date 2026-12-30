from . import BaseAddresses  # 0x817FC000 to 0x817FC3BB (956 bytes)

class CustomAddresses(BaseAddresses):
    BASE = 0x817FC000

    # AP Connection 0x0
    SLOT_NAME = BASE + 0x0 # 128-bit

    LAST_ITEM_INDEX = BASE + 0x10 # 16-bit
    PP_AMOUNT = BASE + 0x12 # 16-bit
    KL = BASE + 0x14
    KL_JGL = KL + 0x0 # 8-bit
    KL_BCH = KL + 0x1 # 8-bit
    KL_RNS = KL + 0x2 # 8-bit
    KL_CVE = KL + 0x3 # 8-bit
    KL_FRS = KL + 0x4 # 8-bit
    KL_CLF = KL + 0x5 # 8-bit
    KL_FCT = KL + 0x6 # 8-bit
    KL_VLC = KL + 0x7 # 8-bit

    MIRROR_SHARDS = BASE + 0x1c # 8-bit
    FACTORY_BUTTONS = BASE + 0x1d # 8-bit
    ORBS = BASE + 0x1e # 8-bit
    KEYS = BASE + 0x1f # 8-bit

    LEVEL_CONNECTION = BASE + 0x20 # 80-bit
    WORLD_CONNECTION = BASE + 0x2a # 16-bit

    CURRENT_LEVEL_PP = BASE + 0x2c # 32-bit
    BOSS_UNLOCK = BASE + 0x30 # 8-bit
    K_LEVEL_UNLOCK = BASE + 0x31 # 8-bit
    SQUAWKS = BASE + 0x32 # 8-bit
    ACTION_BITFIELD = BASE + 0x33 # 8-bit
    # bit 0 = Grab
    # bit 1 = Duck
    # bit 2 = Jump
    # bit 3 = Jump
    # bit 4 = Jump
    # bit 5 = Jump
    # bit 6 = Jump
    # bit 7 = Jump