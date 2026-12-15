
from playwright.sync_api import (
    sync_playwright,
    expect,
    TimeoutError as PlaywrightTimeoutError
)

import config
import helpers
from utils import automation_utils as logger

import time



# =========================================
# 3. CREATE EXPECTED TX
# =========================================

def get_expected_tx(selection_id, price):

    whole, decimal = price.split(".")

    expected_tx = (
        f"AA 00 15 03 "
        f"{selection_id} "
        f"{whole} "
        f"{decimal}"
    )

    return expected_tx


# =========================================
# 4. VERIFY TX
# =========================================

def verify_tx(selection_id, price, tx_lines):

    expected_tx = get_expected_tx(
        selection_id,
        price
    )

    logger.write_log(
        f"EXPECTED TX: {expected_tx}"
    )

    for line in tx_lines:

        if "TX →:" not in line:
            continue

        actual_tx = line.split(
            "TX →:", 1
        )[1]

        actual_tx = " ".join(
            actual_tx.upper().split()
        )

        if actual_tx.startswith(
            expected_tx.upper()
        ):

            logger.write_log(
                f"ACTUAL TX: {actual_tx}"
            )

            return True

    return False


# =========================================
# 5. WAIT FOR EXPECTED TX FRAMES
# =========================================

def wait_for_tx_logs(
    position,
    timeout=30,
    quiet_seconds=2
):

    start_time = time.monotonic()

    last_change_time = start_time

    last_file_size = logger.get_file_position(
        config.USER_ACTIVITY_LOG
    )

    tx_lines = []

    while time.monotonic() - start_time < timeout:

        activity_logs = logger.read_new_logs(
            config.USER_ACTIVITY_LOG,
            position
        )

        tx_lines = []

        for line in activity_logs:

            if (
                "TX →:" in line
                and "AA 00 15 03" in line.upper()
            ):

                tx_lines.append(line)

        current_size = logger.get_file_position(
            config.USER_ACTIVITY_LOG
        )

        if current_size != last_file_size:

            last_file_size = current_size
            last_change_time = time.monotonic()

        # Check all configured expected TX frames
        all_expected_found = True

        for test in config.TEST_CASES:

            selection_id = str(
                test["selection_id"]
            )

            price = str(test["price"])

            expected_tx = get_expected_tx(
                selection_id,
                price
            )

            found = False

            for line in tx_lines:

                if "TX →:" not in line:
                    continue

                actual_tx = line.split(
                    "TX →:", 1
                )[1]

                actual_tx = " ".join(
                    actual_tx.upper().split()
                )

                if actual_tx.startswith(
                    expected_tx.upper()
                ):

                    found = True
                    break

            if not found:

                all_expected_found = False
                break

        if (
            all_expected_found
            and time.monotonic() - last_change_time >= quiet_seconds
        ):

            break

        time.sleep(0.5)

    return tx_lines


# =========================================
# 6. GET SHELF NUMBER
# =========================================

def get_shelf_number(selection_id):

    return int(selection_id) // 10


# =========================================
# 7. PRINT FINAL RESULT
# =========================================

def print_result(
    selection_id,
    price,
    ui,
    app,
    tx,
    database,
    unchanged
):

    logger.write_log("")
    logger.write_log("========== FINAL RESULT ==========")

    logger.write_log(
        f"Selection ID: {selection_id}"
    )

    logger.write_log(
        f"Expected Price: {price}"
    )

    logger.write_log(
        f"UI: {'PASS' if ui else 'FAIL'}"
    )

    logger.write_log(
        f"APP LOG: {'PASS' if app else 'FAIL'}"
    )

    logger.write_log(
        f"TX: {'PASS' if tx else 'FAIL'}"
    )

    logger.write_log(
        f"DATABASE: {'PASS' if database else 'FAIL'}"
    )

    logger.write_log(
        f"UNCHANGED DATA: {'PASS' if unchanged else 'FAIL'}"
    )

    final_result = all([
        ui,
        app,
        tx,
        database,
        unchanged
    ])

    logger.write_log(
        f"FINAL RESULT: {'PASS' if final_result else 'FAIL'}"
    )

    return final_result


# =========================================
def main() -> None:
    # 8. START AUTOMATION
    # =========================================

    logger.write_log("")

    logger.write_log(
        "===================================="
    )

    logger.write_log(
        "SET PRICE AUTOMATION STARTED"
    )

    logger.write_log(
        "===================================="
    )


    with sync_playwright() as p:

        browser = p.chromium.launch(
            headless=False
        )

        page = browser.new_page(
            viewport={
                "width": 800,
                "height": 1280
            }
        )

        try:

            # =================================
            # 9. OPEN SET PRICE PAGE
            # =================================

            page.goto(config.SET_PRICE_URL)

            page.wait_for_load_state(
                "domcontentloaded"
            )

            logger.write_log(
                "SVA SET PRICE PAGE OPENED"
            )

            # =================================
            # 10. STORE ORIGINAL DATABASE DATA
            # =================================

            before_data = {}

            ui_results = {}

            for test in config.TEST_CASES:

                selection_id = str(
                    test["selection_id"]
                )

                before_data[selection_id] = (
                    helpers.get_product(selection_id)
                )

                ui_results[selection_id] = False

            # =================================
            # 11. OPEN SHELF AND ENTER PRICES
            # =================================

            current_shelf = None

            for test in config.TEST_CASES:

                selection_id = str(
                    test["selection_id"]
                )

                price = str(
                    test["price"]
                )

                logger.write_log("")

                logger.write_log(
                    "------------------------------------"
                )

                logger.write_log(
                    f"SELECTION ID: {selection_id}"
                )

                logger.write_log(
                    f"EXPECTED PRICE: {price}"
                )

                if before_data[selection_id] is None:

                    logger.write_log(
                        "PRODUCT NOT FOUND"
                    )

                    continue

                # Calculate shelf number
                shelf_number = get_shelf_number(
                    selection_id
                )

                shelf_name = f"Shelf {shelf_number}"

                logger.write_log(
                    f"SELECTION {selection_id} BELONGS TO {shelf_name}"
                )

                # Open shelf
                if current_shelf != shelf_number:

                    logger.write_log(
                        f"OPENING {shelf_name}"
                    )

                    shelf_button = page.get_by_text(
                        shelf_name,
                        exact=True
                    )

                    try:

                        expect(
                            shelf_button
                        ).to_be_visible(timeout=5000)

                        shelf_button.click()

                        time.sleep(1)

                        current_shelf = shelf_number

                        logger.write_log(
                            f"{shelf_name} OPENED"
                        )

                    except PlaywrightTimeoutError:

                        logger.write_log(
                            f"{shelf_name} NOT FOUND"
                        )

                        continue

                # Find dynamic price input
                price_input = page.locator(
                    f"input[data-id='{selection_id}']"
                )

                logger.write_log(
                    f"INPUT COUNT: {price_input.count()}"
                )

                # Only enter price here.
                # UI verification will happen after Save All.

                try:

                    expect(
                        price_input
                    ).to_be_visible(timeout=5000)

                    price_input.fill(price)

                    logger.write_log(
                        f"PRICE ENTERED: Selection {selection_id} - {price}"
                    )

                except (PlaywrightTimeoutError, AssertionError):

                    logger.write_log(
                        f"PRICE ENTRY FAIL: Selection {selection_id}"
                    )

            # =================================
            # 12. STORE LOG POSITIONS
            # =================================

            app_position = logger.get_file_position(
                config.APP_LOG
            )

            activity_position = logger.get_file_position(
                config.USER_ACTIVITY_LOG
            )

            # =================================
            # 13. CLICK SAVE ALL
            # =================================

            logger.write_log("")

            logger.write_log(
                "========== SAVE ALL =========="
            )

            save_button = page.locator(
                config.SAVE_ALL_BUTTON
            )

            expect(save_button).to_be_visible()

            save_button.click()

            logger.write_log(
                "SAVE ALL: CLICKED"
            )

            # =========================================
            # 14. REFRESH PAGE AND VERIFY UI
            # =========================================

            logger.write_log("")

            logger.write_log(
                "========== REFRESH PAGE =========="
            )

            # Wait until Save All finishes
            try:

                expect(
                    save_button
                ).to_be_enabled(timeout=50000)

                logger.write_log(
                    "SAVE ALL COMPLETED"
                )

            except (PlaywrightTimeoutError, AssertionError):

                logger.write_log(
                    "WARNING: SAVE COMPLETION NOT CONFIRMED"
                )

            # Refresh page
            page.reload(
                wait_until="domcontentloaded"
            )

            logger.write_log(
                "PAGE REFRESHED SUCCESSFULLY"
            )

            time.sleep(2)

            # =========================================
            # VERIFY PRICE AFTER REFRESH
            # =========================================

            logger.write_log("")

            logger.write_log(
                "========== UI VERIFICATION AFTER REFRESH =========="
            )

            for test in config.TEST_CASES:

                selection_id = str(
                    test["selection_id"]
                )

                price = str(
                    test["price"]
                )

                logger.write_log("")

                logger.write_log(
                    f"CHECKING SELECTION: {selection_id}"
                )

                logger.write_log(
                    f"EXPECTED PRICE: {price}"
                )

                # Check product exists
                if (
                    selection_id not in before_data
                    or before_data[selection_id] is None
                ):

                    ui_results[selection_id] = False

                    logger.write_log(
                        f"UI PRICE: FAIL - Selection {selection_id} not found"
                    )

                    continue

                # Calculate shelf number
                shelf_number = get_shelf_number(
                    selection_id
                )

                shelf_name = f"Shelf {shelf_number}"

                # Find shelf tab
                shelf_button = page.get_by_text(
                    shelf_name,
                    exact=True
                )

                try:

                    expect(
                        shelf_button
                    ).to_be_visible(timeout=10000)

                    shelf_button.click()

                    time.sleep(1)

                    logger.write_log(
                        f"{shelf_name} OPENED AFTER REFRESH"
                    )

                    # Find selection price input
                    price_input = page.locator(
                        f"input[data-id='{selection_id}']"
                    )

                    expect(
                        price_input
                    ).to_be_visible(timeout=2000)

                    # Verify saved price after refresh
                    expect(
                        price_input
                    ).to_have_value(
                        price,
                        timeout=5000
                    )

                    ui_results[selection_id] = True

                    logger.write_log(
                        f"UI PRICE: PASS - Selection {selection_id} - {price}"
                    )

                except (PlaywrightTimeoutError, AssertionError):

                    ui_results[selection_id] = False

                    logger.write_log(
                        f"UI PRICE: FAIL - Selection {selection_id} - Expected {price}"
                    )

            # =================================
            # 15. READ APP SHELL BUFFER
            # =================================

            time.sleep(2)

            app_logs = logger.read_new_logs(
                config.APP_LOG,
                app_position
            )

            logger.write_log("")

            logger.write_log(
                "========== APP SHELL BUFFER =========="
            )

            for line in app_logs:

                logger.write_log(line)

            # =================================
            # 16. COLLECT NEW TX FRAMES
            # =================================

            logger.write_log("")

            logger.write_log(
                "========== USER ACTIVITY LOG =========="
            )

            tx_lines = wait_for_tx_logs(
                activity_position,
                timeout=30,
                quiet_seconds=2
            )

            logger.write_log(
                f"TOTAL NEW TX LINES FOUND: {len(tx_lines)}"
            )

            for line in tx_lines:

                logger.write_log(line)

            logger.write_log(
                "TX COLLECTION COMPLETED"
            )

            # =================================
            # 17. VERIFY EACH TEST CASE
            # =================================

            total_pass = 0
            total_fail = 0

            for test in config.TEST_CASES:

                selection_id = str(
                    test["selection_id"]
                )

                price = str(
                    test["price"]
                )

                logger.write_log("")

                logger.write_log(
                    "===================================="
                )

                logger.write_log(
                    f"VERIFY SELECTION: {selection_id}"
                )

                logger.write_log(
                    f"EXPECTED PRICE: {price}"
                )

                logger.write_log(
                    "===================================="
                )

                ui_pass = ui_results[selection_id]

                app_pass = False
                tx_pass = False
                db_pass = False
                unchanged_pass = False

                before = before_data[selection_id]

                if before is None:

                    result = print_result(
                        selection_id,
                        price,
                        ui_pass,
                        False,
                        False,
                        False,
                        False
                    )

                    if result:
                        total_pass += 1
                    else:
                        total_fail += 1

                    continue

                # Verify App Shell Buffer
                expected_app_text = (
                    f"Updating selection_id {selection_id} "
                    f"with value {price}"
                )

                app_pass = any(
                    expected_app_text in line
                    for line in app_logs
                )

                logger.write_log(
                    f"APP LOG: {'PASS' if app_pass else 'FAIL'}"
                )

                # Verify TX
                tx_pass = verify_tx(
                    selection_id,
                    price,
                    tx_lines
                )

                logger.write_log(
                    f"TX VERIFICATION: {'PASS' if tx_pass else 'FAIL'}"
                )

                # Verify Database
                after = helpers.get_product(
                    selection_id
                )

                if after is not None:

                    logger.write_log(
                        f"DATABASE PRICE: {after['price']}"
                    )

                    db_pass = (
                        abs(
                            float(after["price"]) - float(price)
                        ) < 0.000001
                    )

                    unchanged_pass = all(
                        before[key] == after[key]
                        for key in before
                        if key != "price" and key in after
                    )

                logger.write_log(
                    f"DATABASE: {'PASS' if db_pass else 'FAIL'}"
                )

                logger.write_log(
                    f"PRODUCT NAME / AVAILABILITY: "
                    f"{'PASS' if unchanged_pass else 'FAIL'}"
                )

                # Final Result
                result = print_result(
                    selection_id,
                    price,
                    ui_pass,
                    app_pass,
                    tx_pass,
                    db_pass,
                    unchanged_pass
                )

                if result:
                    total_pass += 1
                else:
                    total_fail += 1

            # =================================
            # 18. AUTOMATION SUMMARY
            # =================================

            logger.write_log("")

            logger.write_log(
                "===================================="
            )

            logger.write_log(
                "SET PRICE AUTOMATION SUMMARY"
            )

            logger.write_log(
                "===================================="
            )

            logger.write_log(
                f"TOTAL TEST CASES: {len(config.TEST_CASES)}"
            )

            logger.write_log(
                f"PASS: {total_pass}"
            )

            logger.write_log(
                f"FAIL: {total_fail}"
            )

            logger.write_log("")

            logger.write_log(
                "SET PRICE TEST COMPLETED"
            )

            # =================================
            # 19. CLOSE BROWSER AUTOMATICALLY
            # =================================

            logger.write_log(
                "Browser will close automatically in 1 seconds..."
            )

            time.sleep(1)

            logger.write_log(
                "Closing browser automatically..."
            )

        finally:

            browser.close()


if __name__ == "__main__":
    logger.start_run(config.LOG_DIRECTORY)
    main()
