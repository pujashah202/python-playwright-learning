
from pathlib import Path


# =========================================
# SET PRICE CONFIGURATION
# =========================================

SET_PRICE_URL = "http://127.0.0.1:5000/service/set-price"

DB_PATH = "/home/puja-sakchha/.sva-files/db/sva.db"


# =========================================
# LOG FILES
# =========================================
LOG_DIRECTORY = Path(__file__).resolve().parent / "logs"

APP_LOG = "/home/puja-sakchha/.sva-files/logs/app_shell_buffer.log"

USER_ACTIVITY_LOG = "/home/puja-sakchha/.sva-files/logs/userActivity.log"


# =========================================
# SET PRICE - DYNAMIC SELECTION IDs
# =========================================

SELECTION_A_ID = "60"
SELECTION_B_ID = "53"


# =========================================
# SET PRICE - DYNAMIC PRICES
# =========================================

SELECTION_A_PRICE = "11.11"
SELECTION_B_PRICE = "12.12"


# =========================================
# SET PRICE - DYNAMIC SELECTORS
# =========================================

SELECTION_A_SELECTOR = f"input[data-id='{SELECTION_A_ID}']"

SELECTION_B_SELECTOR = f"input[data-id='{SELECTION_B_ID}']"


# =========================================
# SHELF NAVIGATION
# =========================================

SHELF_3_TEXT = "Shelf 3"


# =========================================
# SAVE ALL
# =========================================

SAVE_ALL_BUTTON = "xpath=/html/body/div[1]/section/button"


# =========================================
# SET PRICE TEST CASES
# =========================================

TEST_CASES = [

    {
        "selection_id": SELECTION_A_ID,
        "price": SELECTION_A_PRICE
    },

    {
        "selection_id": SELECTION_B_ID,
        "price": SELECTION_B_PRICE
    }

]


# =========================================
# KEYPAD MODE CONFIGURATION
# =========================================

KEYPAD_URL = "http://127.0.0.1:5000/"

# VKP-01 - Vend
KEYPAD_SELECTION_ID = "56"


# =========================================
# KEYPAD MODE BUTTONS
# =========================================

BUY_BUTTON = "xpath=/html/body/div[1]/main/section[4]/button[2]"

CANCEL_BUTTON = "xpath=/html/body/div[1]/main/section[4]/button[1]"



# =========================================
# SET PRICE CONFIGURATION
# =========================================

SET_PRICE_URL = "http://127.0.0.1:5000/service/set-price"

DB_PATH = "/home/puja-sakchha/.sva-files/db/sva.db"


# =========================================
# LOG FILES
# =========================================


USER_ACTIVITY_LOG = "/home/puja-sakchha/.sva-files/logs/userActivity.log"


# =========================================
# SET PRICE - DYNAMIC SELECTION IDs
# =========================================

SELECTION_A_ID = "60"
SELECTION_B_ID = "53"


# =========================================
# SET PRICE - DYNAMIC PRICES
# =========================================

SELECTION_A_PRICE = "11.11"
SELECTION_B_PRICE = "12.12"


# =========================================
# SET PRICE - DYNAMIC SELECTORS
# =========================================

SELECTION_A_SELECTOR = f"input[data-id='{SELECTION_A_ID}']"

SELECTION_B_SELECTOR = f"input[data-id='{SELECTION_B_ID}']"


# =========================================
# SHELF NAVIGATION
# =========================================

SHELF_3_TEXT = "Shelf 3"


# =========================================
# SAVE ALL
# =========================================

SAVE_ALL_BUTTON = "xpath=/html/body/div[1]/section/button"


# =========================================
# SET PRICE TEST CASES
# =========================================

TEST_CASES = [

    {
        "selection_id": SELECTION_A_ID,
        "price": SELECTION_A_PRICE
    },

    {
        "selection_id": SELECTION_B_ID,
        "price": SELECTION_B_PRICE
    }

]


# =========================================
# GRID MODE CONFIGURATION
# =========================================
GRID_SELECTION_ID = "21"
TARGET_SHELF = "Shelf 2"

GRID_MODE_BUTTON = "xpath=/html/body/header/div[2]/button/img"

PREVIOUS_SHELF_BUTTON = "xpath=/html/body/div[1]/main/section[3]/div/div[2]/button[1]"
NEXT_SHELF_BUTTON = "xpath=/html/body/div[1]/main/section[3]/div/div[2]/button[2]"


# =========================================
# CONFIGURATION VALUE MAPPING
# =========================================

ON = "01"
OFF = "00"

LANGUAGE_VALUES = {
    "English": "00",
    "Spanish": "01",
    "French": "02",
}

DEX_VALUES = {
    "TRADE": "00",
    "COKE": "01",
    "PEPSI": "02",
}
LANGUAGE_BUTTON = "xpath=/html/body/div[1]/section/div[1]/button"
MULTI_PRICE_BUTTON = "xpath=/html/body/div[1]/section/div[2]/button"

MIS_AUTO_RESET_BUTTON = "xpath=/html/body/div[1]/section/div[3]/button"

CUSTOMER_OVER_PAY_BUTTON = "xpath=/html/body/div[1]/section/div[4]/button"

SAVE_CREDIT_TIMER_BUTTON = "xpath=/html/body/div[1]/section/div[5]/button"

FORCE_VEND_BUTTON = "xpath=/html/body/div[1]/section/div[6]/button"

MULTI_VEND_BUTTON = "xpath=/html/body/div[1]/section/div[7]/button"

DENY_ESCROW_BUTTON = "xpath=/html/body/div[1]/section/div[8]/button"

MIS_AUTO_RESET_DEX_BUTTON = "xpath=/html/body/div[1]/section/div[9]/button"

DOUBLE_TALK_BUTTON = "xpath=/html/body/div[1]/section/div[10]/button"

SET_NUM_TRAYS_BUTTON = "xpath=/html/body/div[1]/section/div[11]/button"
DEX_VERSION_BUTTON = "xpath=/html/body/div[1]/section/div[12]/button"
SAVE_CONFIGURATION_BUTTON = "xpath=/html/body/div[1]/section/button"


CONFIGURATION_TX = {

    "CFG-02": {
        "name": "Multi Price",
        "key": "multi_price",
        "ON": "AA 00 19 0F 01 01 00 01 01 01 01 01 01 01 01 00",
        "OFF": "AA 00 19 0F 00 01 00 01 01 01 01 01 01 01 01 00"
    },

    "CFG-03": {
        "name": "MIS Auto Reset",
        "key": "mis_auto_reset",
        "ON": "AA 00 19 0F 01 00 00 01 01 01 01 01 01 01 01 00",
        "OFF": "AA 00 19 0F 01 01 00 01 01 01 01 01 01 01 01 00"
    },

    "CFG-04": {
        "name": "Customer Over Pay",
        "key": "customer_overpay",
        "ON": "AA 00 19 0F 01 01 01 01 01 01 01 01 01 01 01 00",
        "OFF": "AA 00 19 0F 01 01 00 01 01 01 01 01 01 01 01 00"
    },

    "CFG-05": {
        "name": "Save Credit Timer",
        "key": "save_credit_timer",
        "ON": "AA 00 19 0F 01 01 00 01 01 01 01 01 01 01 01 00",
        "OFF": "AA 00 19 0F 01 01 00 00 01 01 01 01 01 01 01 00"
    },

    "CFG-06": {
        "name": "Force Vend",
        "key": "force_vend",
        "ON": "AA 00 19 0F 00 00 00 00 01 00 00 00 00 00 01 00",
        "OFF": "AA 00 19 0F 00 00 00 00 00 00 00 00 00 00 01 00"
    },

    "CFG-07": {
        "name": "Multi Vend",
        "key": "multi_vend",
        "ON": "AA 00 19 0F 00 00 00 00 00 01 00 00 00 00 01 00",
        "OFF": "AA 00 19 0F 00 00 00 00 00 00 00 00 00 00 01 00"
    },

    "CFG-08": {
        "name": "Deny Escrow",
        "key": "deny_escrow",
        "ON": "AA 00 19 0F 01 01 00 01 01 01 01 01 01 01 01 00",
        "OFF": "AA 00 19 0F 01 01 00 01 01 01 00 01 01 01 01 00"
    },

    "CFG-09": {
        "name": "MIS Auto Reset with DEX",
        "key": "mis_auto_reset_w_dex",
        "ON": "AA 00 19 0F 01 01 00 01 01 01 01 00 01 01 01 00",
        "OFF": "AA 00 19 0F 01 01 00 01 01 01 01 01 01 01 01 00"
    },

    "CFG-10": {
        "name": "Double Talk",
        "key": "double_talk",
        "ON": "AA 00 19 0F 01 01 00 01 01 01 01 01 01 01 01 00",
        "OFF": "AA 00 19 0F 01 01 00 01 01 01 01 01 00 01 01 00"
    },

    "CFG-11": {
        "name": "Set Number of Trays",
        "key": "set_num_trays",
        "ON": "AA 00 19 0F 01 01 00 01 01 01 01 01 01 01 01 00",
        "OFF": "AA 00 19 0F 01 01 00 01 01 01 01 01 01 00 01 00"
    }
}
