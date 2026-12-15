
from playwright.sync_api import (
    sync_playwright,
    expect,
    TimeoutError as PlaywrightTimeoutError
)

import config
import vendingkp
import time
import re
from utils import automation_utils as logger


# ============================================================
# 1. CONFIGURATION
# ============================================================

# VGR-01 - VEND

VEND_SELECTION_ID = str(config.GRID_SELECTION_ID)
VEND_TARGET_SHELF = config.TARGET_SHELF

EXPECTED_VEND_TX = "AA 00 11 02 02 01"


# VGR-02 - CANCEL

CANCEL_SELECTION_ID = "38"
CANCEL_TARGET_SHELF = "Shelf 2"

EXPECTED_CANCEL_TX = "AA 00 12 00 E7 CC"


# GRID MODE

GRID_MODE_BUTTON = config.GRID_MODE_BUTTON
PREVIOUS_SHELF_BUTTON = config.PREVIOUS_SHELF_BUTTON
NEXT_SHELF_BUTTON = config.NEXT_SHELF_BUTTON

USER_ACTIVITY_LOG = config.USER_ACTIVITY_LOG


# ============================================================
# 2. OPEN GRID MODE
# ============================================================

def open_grid_mode(page):

    logger.write_log("")
    logger.write_log("OPENING GRID MODE")

    page.locator(GRID_MODE_BUTTON).click()

    expect(
        page.locator(".shelf-label")
    ).to_be_visible(timeout=10000)

    logger.write_log("GRID MODE OPENED")


# ============================================================
# 3. NAVIGATE TO TARGET SHELF
# ============================================================

def navigate_to_shelf(page, target_shelf):

    shelf_label = page.locator(".shelf-label")

    target_match = re.search(
        r"\d+",
        target_shelf
    )

    if not target_match:

        raise Exception(
            f"Invalid target shelf: {target_shelf}"
        )

    target_number = int(target_match.group())

    logger.write_log(
        f"TARGET SHELF: {target_shelf}"
    )

    for _ in range(10):

        current_shelf = shelf_label.inner_text()

        current_match = re.search(
            r"\d+",
            current_shelf
        )

        if not current_match:

            raise Exception(
                f"Unable to read shelf: {current_shelf}"
            )

        current_number = int(
            current_match.group()
        )

        logger.write_log(
            f"CURRENT SHELF: {current_shelf}"
        )

        if current_number == target_number:

            logger.write_log(
                "TARGET SHELF OPENED"
            )

            return True

        if current_number < target_number:

            page.locator(
                NEXT_SHELF_BUTTON
            ).click()

        else:

            page.locator(
                PREVIOUS_SHELF_BUTTON
            ).click()

        expect(
            shelf_label
        ).not_to_have_text(
            current_shelf,
            timeout=5000
        )

    raise Exception(
        f"Could not reach {target_shelf}"
    )


# ============================================================
# 4. SELECT GRID PRODUCT
# ============================================================

def select_grid_product(page, selection_id):

    logger.write_log(
        f"SELECTING PRODUCT: {selection_id}"
    )

    product = page.locator(
        f".product-cell[data-id='{selection_id}']"
    )

    expect(
        product
    ).to_be_visible(timeout=10000)

    product.click()

    logger.write_log(
        f"SELECTION ENTERED: {selection_id}"
    )

    buy_button = page.get_by_role(
        "button",
        name="BUY",
        exact=True
    )

    try:

        expect(
            buy_button
        ).to_be_enabled(timeout=5000)

        logger.write_log(
            "PRODUCT AVAILABLE: PASS"
        )

        return buy_button, True

    except AssertionError:

        logger.write_log(
            "PRODUCT AVAILABLE: FAIL"
        )

        return buy_button, False


# ============================================================
# 6. DISPLAY RESPONSE VERIFICATION
# ============================================================

def verify_display_messages(activity_logs):

    display_results = {
        "NOW DISPENSING": False,
        "PLS REMOVE PRODUCT": False,
        "BUCKET CLOSE": False
    }

    display_lines = []

    for line in activity_logs:

        upper_line = line.upper()

        if (
            "NOW DISPENSING" in upper_line
            or "PLS REMOVE PRODUCT" in upper_line
            or "BUCKET CLOSE" in upper_line
        ):

            display_lines.append(
                line.strip()
            )

        if "NOW DISPENSING" in upper_line:

            display_results["NOW DISPENSING"] = True

        if "PLS REMOVE PRODUCT" in upper_line:

            display_results["PLS REMOVE PRODUCT"] = True

        if "BUCKET CLOSE" in upper_line:

            display_results["BUCKET CLOSE"] = True

    return display_results, display_lines


# ============================================================
# 7. VGR-01 - VEND TEST
# ============================================================

def test_vgr_01(page):

    logger.write_log("")
    logger.write_log(
        "========== VGR-01 VEND TEST =========="
    )

    logger.write_log(
        f"SELECTION ID: {VEND_SELECTION_ID}"
    )

    navigate_to_shelf(
        page,
        VEND_TARGET_SHELF
    )

    buy_button, product_available = select_grid_product(
        page,
        VEND_SELECTION_ID
    )

    # Default results

    vend_result = False
    dispensing_animation = False

    display_results = {
        "NOW DISPENSING": False,
        "PLS REMOVE PRODUCT": False,
        "BUCKET CLOSE": False
    }

    display_lines = []

    actual_tx = "NOT FOUND"

    # --------------------------------------------------------
    # BUY AND VEND
    # --------------------------------------------------------

    if product_available:

        # Capture log position before clicking BUY.

        position = logger.get_file_position(USER_ACTIVITY_LOG)

        buy_button.click()

        logger.write_log(
            "BUY BUTTON: CLICKED"
        )

        # ----------------------------------------------------
        # DISPENSING ANIMATION
        # ----------------------------------------------------

        try:

            expect(
                page.locator(
                    "#vending-animation-overlay"
                )
            ).to_be_visible(timeout=10000)

            dispensing_animation = True

        except PlaywrightTimeoutError:

            dispensing_animation = False

        logger.write_log(
            f"DISPENSING ANIMATION: "
            f"{'PASS' if dispensing_animation else 'FAIL'}"
        )

        # ----------------------------------------------------
        # VEND TX AND DISPLAY RESPONSES
        # ----------------------------------------------------

        logger.write_log(
            f"EXPECTED VEND TX: {EXPECTED_VEND_TX}"
        )

        start_time = time.time()

        while time.time() - start_time < 20:

            activity_logs = logger.read_new_logs(
                USER_ACTIVITY_LOG,
                position
            )

            combined_logs = "\n".join(
                activity_logs
            )

            frames = vendingkp.extract_frames(
                combined_logs
            )

            # Compare TX prefix because actual frame
            # also contains CRC bytes.

            vend_txs = [
                item["frame"]
                for item in frames
                if (
                    item["direction"] == "TX"
                    and item["frame"].startswith(
                        EXPECTED_VEND_TX
                    )
                )
            ]

            if vend_txs:

                actual_tx = vend_txs[0]

            display_results, display_lines = (
                verify_display_messages(activity_logs)
            )

            if (
                actual_tx != "NOT FOUND"
                and all(display_results.values())
            ):

                break

            page.wait_for_timeout(500)

        vend_result = (
            actual_tx.startswith(EXPECTED_VEND_TX)
            if actual_tx != "NOT FOUND"
            else False
        )

    else:

        logger.write_log(
            "BUY BUTTON: NOT CLICKED - PRODUCT UNAVAILABLE"
        )

        logger.write_log(
            f"EXPECTED VEND TX: {EXPECTED_VEND_TX}"
        )

    # --------------------------------------------------------
    # PRINT ACTUAL VEND TX
    # --------------------------------------------------------

    logger.write_log(
        f"ACTUAL VEND TX: {actual_tx}"
    )

    # --------------------------------------------------------
    # PRINT DISPLAY RESPONSES
    # --------------------------------------------------------

    logger.write_log(
        f"DISPLAY x95 RESPONSES FOUND: {len(display_lines)}"
    )

    for line in display_lines:

        logger.write_log(
            f"DISPLAY RESPONSE: {line}"
        )

    # --------------------------------------------------------
    # VGR-01 RESULT
    # --------------------------------------------------------

    return vendingkp.print_result(
        "VGR-01",
        {
            "PRODUCT AVAILABLE": product_available,
            "VEND TX": vend_result,
            "DISPENSING ANIMATION": dispensing_animation,
            "DISPLAY x95 - NOW DISPENSING":
                display_results["NOW DISPENSING"],
            "DISPLAY x95 - PLS REMOVE PRODUCT":
                display_results["PLS REMOVE PRODUCT"],
            "DISPLAY x95 - BUCKET CLOSE":
                display_results["BUCKET CLOSE"]
        }
    )


# ============================================================
# 8. VGR-02 - CANCEL TEST
# ============================================================

def test_vgr_02(page):

    logger.write_log("")
    logger.write_log(
        "========== VGR-02 CANCEL TEST =========="
    )

    logger.write_log(
        f"CANCEL SELECTION ID: {CANCEL_SELECTION_ID}"
    )

    navigate_to_shelf(
        page,
        CANCEL_TARGET_SHELF
    )

    # Select product 38.

    buy_button, product_available = select_grid_product(
        page,
        CANCEL_SELECTION_ID
    )

    actual_tx = "NOT FOUND"

    # --------------------------------------------------------
    # CANCEL
    # --------------------------------------------------------

    if product_available:

        # Capture log position before clicking CANCEL.

        position = logger.get_file_position(USER_ACTIVITY_LOG)

        cancel_button = page.get_by_role(
            "button",
            name="CANCEL",
            exact=True
        )

        expect(
            cancel_button
        ).to_be_enabled(timeout=5000)

        cancel_button.click()

        logger.write_log(
            "CANCEL BUTTON: CLICKED"
        )

        # ----------------------------------------------------
        # CANCEL TX VERIFICATION
        # ----------------------------------------------------

        logger.write_log(
            f"EXPECTED CANCEL TX: {EXPECTED_CANCEL_TX}"
        )

        start_time = time.time()

        latest_activity_logs = []

        while time.time() - start_time < 15:

            activity_logs = logger.read_new_logs(
                USER_ACTIVITY_LOG,
                position
            )

            latest_activity_logs = activity_logs

            combined_logs = "\n".join(
                activity_logs
            )

            frames = vendingkp.extract_frames(
                combined_logs
            )

            cancel_txs = [
                item["frame"]
                for item in frames
                if (
                    item["direction"] == "TX"
                    and item["frame"] == EXPECTED_CANCEL_TX
                )
            ]

            if cancel_txs:

                actual_tx = cancel_txs[0]
                break

            page.wait_for_timeout(500)

    else:

        logger.write_log(
            "CANCEL BUTTON: NOT CLICKED - PRODUCT UNAVAILABLE"
        )

        logger.write_log(
            f"EXPECTED CANCEL TX: {EXPECTED_CANCEL_TX}"
        )

        latest_activity_logs = []

    # --------------------------------------------------------
    # PRINT ACTUAL CANCEL TX
    # --------------------------------------------------------

    logger.write_log(
        f"ACTUAL CANCEL TX: {actual_tx}"
    )

    if actual_tx == "NOT FOUND":

        logger.write_log(
            "NEW ACTIVITY LOG ENTRIES:"
        )

        for line in latest_activity_logs:

            logger.write_log(
                f"ACTIVITY LOG: {line.strip()}"
            )

    # --------------------------------------------------------
    # VGR-02 RESULT
    # --------------------------------------------------------

    return vendingkp.print_result(
        "VGR-02",
        {
            "PRODUCT AVAILABLE": product_available,
            "COMPLETE CANCEL TX":
                actual_tx == EXPECTED_CANCEL_TX
        }
    )


# ============================================================
# 9. FINAL GRID MODE SUMMARY
# ============================================================

def print_grid_final_summary(test_results):

    logger.write_log("")
    logger.write_log("====================================")
    logger.write_log("FINAL GRID MODE TEST SUMMARY")
    logger.write_log("====================================")

    completed_results = []

    for test_id, result in test_results.items():

        if result is None:

            status = "NOT RUN"

        else:

            status = "PASS" if result else "FAIL"

            completed_results.append(result)

        logger.write_log(
            f"{test_id}: {status}"
        )

    if (
        len(completed_results) == 2
        and all(completed_results)
    ):

        final_status = "PASS"

    elif completed_results:

        final_status = "FAIL"

    else:

        final_status = "NOT COMPLETED"

    logger.write_log("------------------------------------")

    logger.write_log(
        f"OVERALL TEST RESULT: {final_status}"
    )

    logger.write_log("====================================")


# ============================================================
# 10. MAIN GRID MODE AUTOMATION
# ============================================================

def main():

    logger.write_log("")
    logger.write_log("====================================")
    logger.write_log("GRID MODE AUTOMATION STARTED")
    logger.write_log("====================================")

    test_results = {
        "VGR-01": None,
        "VGR-02": None
    }

    with sync_playwright() as p:

        browser = p.chromium.launch(
            headless=False
        )

        page = browser.new_page(
            viewport={
                "width": 800,
                "height": 1000
            }
        )

        try:

            vendingkp.open_customer_screen(page)

            open_grid_mode(page)

            # ------------------------------------------------
            # VGR-01
            # ------------------------------------------------

            try:

                test_results["VGR-01"] = test_vgr_01(
                    page
                )

            except Exception as error:

                logger.write_log(
                    f"VGR-01 AUTOMATION ERROR: "
                    f"{type(error).__name__}: {error}"
                )

            # ------------------------------------------------
            # VGR-02
            # ------------------------------------------------

            try:

                test_results["VGR-02"] = test_vgr_02(
                    page
                )

            except Exception as error:

                logger.write_log(
                    f"VGR-02 AUTOMATION ERROR: "
                    f"{type(error).__name__}: {error}"
                )

        except Exception as error:

            logger.write_log(
                f"AUTOMATION ERROR: "
                f"{type(error).__name__}: {error}"
            )

        finally:

            print_grid_final_summary(
                test_results
            )

            logger.write_log("")
            logger.write_log(
                "GRID MODE AUTOMATION COMPLETED"
            )

            logger.write_log(
                "BROWSER WILL CLOSE AUTOMATICALLY IN 2 SECONDS"
            )

            page.wait_for_timeout(2000)

            browser.close()

            logger.write_log(
                "BROWSER CLOSED"
            )


if __name__ == "__main__":
    logger.start_run(config.LOG_DIRECTORY)
    main()
