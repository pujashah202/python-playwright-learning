
from collections.abc import Callable

import config
import test_set_price
import vendingkp
import vendingvgr
import Configuration

from utils import automation_utils


# =========================================
# AUTOMATION LIST
# =========================================

AUTOMATIONS: dict[str, tuple[str, Callable[[], None]]] = {

    "1": ("Keypad vending", vendingkp.main),

    "2": ("Grid vending", vendingvgr.main),

    "3": ("Set-price test", test_set_price.main),

   "4": ("Configuration test", Configuration.main),

}


# =========================================
# SELECT AUTOMATION
# =========================================

def select_automations() -> list[tuple[str, Callable[[], None]]]:

    while True:

        print("\nSelect automation to run:")

        for choice, (name, _) in AUTOMATIONS.items():
            print(f"{choice}. {name}")

        print("0. Exit")

        selection = input(
            "Enter choice(s), comma-separated if needed: "
        )

        choices = [
            choice.strip()
            for choice in selection.split(",")
        ]

        if choices == ["0"]:
            return []

        # Run only Configuration
        if choices == ["4"]:
            return [AUTOMATIONS["4"]]

        # Validate other selections
        if (
            choices
            and all(choice in AUTOMATIONS for choice in choices)
            and len(choices) == len(set(choices))
        ):
            return [
                AUTOMATIONS[choice]
                for choice in choices
            ]

        print("Invalid choice. Enter 1, 2, 3, 4, or 0.")


# =========================================
# MAIN AUTOMATION
# =========================================

# def main() -> None:

#     selected_automations = select_automations()

#     if not selected_automations:
#         print("No automations selected. Exiting.")
#         return

#     # Start automation log
#     log_file = automation_utils.start_run(
#         config.LOG_DIRECTORY
#     )

#     automation_utils.write_log(
#         f"RUN LOG: {log_file}"
#     )

#     automation_utils.write_log(
#         "AUTOMATION SUITE STARTED"
#     )

#     # Run selected automations
#     for name, run_automation in selected_automations:

#         automation_utils.write_log(
#             f"Starting {name}"
#         )

#         run_automation()

#         automation_utils.write_log(
#             f"Completed {name}"
#         )

#     automation_utils.write_log(
#         "AUTOMATION SUITE COMPLETED"
#     )


# =========================================
# MAIN AUTOMATION
# =========================================

def main() -> None:

    # Start automation log
    log_file = automation_utils.start_run(
        config.LOG_DIRECTORY
    )

    automation_utils.write_log(
        f"RUN LOG: {log_file}"
    )

    automation_utils.write_log(
        "AUTOMATION SUITE STARTED"
    )

    while True:

        selected_automations = select_automations()

        if not selected_automations:
            print("Exiting Automation.")
            break

        # Run selected automations
        for name, run_automation in selected_automations:

            automation_utils.write_log(
                f"Starting {name}"
            )

            run_automation()

            automation_utils.write_log(
                f"Completed {name}"
            )

        print("\n================================")
        print("AUTOMATION EXECUTION COMPLETED")
        print("RETURNING TO MAIN MENU")
        print("================================")

    automation_utils.write_log(
        "AUTOMATION SUITE COMPLETED"
    )


# =========================================
# PROGRAM START
# =========================================


# =========================================
# PROGRAM START
# =========================================
if __name__ == "__main__":
    main()
