
from playwright.sync_api import (
    sync_playwright,
    expect,
    TimeoutError as PlaywrightTimeoutError
)

import config
import time
import re
from utils import automation_utils as logger

# ============================================================
# 1. CONFIGURATION
# ============================================================

SELECTION_ID = str(config.KEYPAD_SELECTION_ID)
CANCEL_SELECTION_ID = "45"

BUY_BUTTON = config.BUY_BUTTON
CANCEL_BUTTON = config.CANCEL_BUTTON

APP_LOG = config.APP_LOG
USER_ACTIVITY_LOG = config.USER_ACTIVITY_LOG

EXPECTED_STATUS_TX = "AA 00 1C 00 C4 C3"
EXPECTED_STATUS_RX = "AA 00 92 02 FC 54"

EXPECTED_DISPLAY_TX = "AA 00 1A 00 6E 65"

EXPECTED_CANCEL_TX = "AA 00 12 00 E7 CC"


# ============================================================
# 3. FRAME FUNCTIONS
# ============================================================

def normalize_frame(frame):

    return " ".join(
        re.findall(r"[0-9A-Fa-f]{2}", frame)
    ).upper()


def extract_frames(log_text):

    frames = []

    for line in log_text.splitlines():

        match = re.search(
            r"\b(TX|RX)\s*(?:→|←)?\s*[:=]\s*(.*)$",
            line,
            re.IGNORECASE
        )

        if not match:
            continue

        direction = match.group(1).upper()
        frame_text = match.group(2)

        byte_values = re.findall(
            r"(?<![0-9A-Fa-f])[0-9A-Fa-f]{2}(?![0-9A-Fa-f])",
            frame_text
        )

        if byte_values:

            frames.append({
                "direction": direction,
                "frame": " ".join(byte_values).upper()
            })

    return frames


def print_result(test_id, results):

    logger.write_log("")
    logger.write_log(f"========== {test_id} RESULT ==========")

    for name, result in results.items():

        status = "PASS" if result else "FAIL"

        logger.write_log(f"{name}: {status}")

    overall = all(results.values())

    logger.write_log(
        f"{test_id}: {'PASS' if overall else 'FAIL'}"
    )

    return overall


def print_final_summary(test_results):

    logger.write_log("")
    logger.write_log("====================================")
    logger.write_log("FINAL TEST SUMMARY")
    logger.write_log("====================================")

    completed_results = []

    for test_id, result in test_results.items():

        if result is None:

            status = "NOT RUN"

        else:

            status = "PASS" if result else "FAIL"
            completed_results.append(result)

        logger.write_log(f"{test_id}: {status}")

    if (
        completed_results
        and all(completed_results)
        and len(completed_results) == 4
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
# 4. CUSTOMER SCREEN
# ============================================================

def open_customer_screen(page):

    logger.write_log("OPENING CUSTOMER SCREEN")

    page.goto(config.KEYPAD_URL)

    logger.write_log("WAITING FOR TOUCH TO START")

    touch_button = page.get_by_text(
        "Touch To Start",
        exact=False
    )

    try:

        # Wait until the element is actually visible.
        # Do not click a hidden element.

        touch_button.wait_for(
            state="visible",
            timeout=60000
        )

        touch_button.click()

        logger.write_log("TOUCH TO START: CLICKED")
        logger.write_log("CUSTOMER SCREEN STARTED")
        logger.write_log(f"CURRENT URL: {page.url}")

    except PlaywrightTimeoutError:

        raise Exception(
            "Touch To Start did not become visible "
            "within 60 seconds. Check simulator startup."
        )


# ============================================================
# 5. ENTER SELECTION
# ============================================================

def enter_selection(page, selection_id):

    selection_id = str(selection_id)

    logger.write_log(
        f"ENTERING SELECTION ID: {selection_id}"
    )

    for digit in selection_id:

        button = page.get_by_role(
            "button",
            name=digit,
            exact=True
        )

        try:

            button.click(timeout=3000)

        except PlaywrightTimeoutError:

            page.locator("main").get_by_text(
                digit,
                exact=True
            ).click()

        page.wait_for_timeout(300)

    logger.write_log(
        f"SELECTION ENTERED: {selection_id}"
    )


# ============================================================
# 6. VKP-01 - VEND TEST
# ============================================================

def get_expected_vend_tx(selection_id):

    selection_id = str(selection_id)

    if len(selection_id) != 2 or not selection_id.isdigit():

        raise ValueError(
            "Selection ID must contain exactly 2 digits"
        )

    return (
        f"AA 00 11 02 "
        f"{int(selection_id[0]):02X} "
        f"{int(selection_id[1]):02X}"
    )


def test_vkp_01(page):

    logger.write_log("")
    logger.write_log("========== VKP-01 VEND TEST ==========")

    logger.write_log(
        f"SELECTION ID: {SELECTION_ID}"
    )

    enter_selection(page, SELECTION_ID)

    page.wait_for_timeout(5000)

    buy_button = page.locator(BUY_BUTTON)

    product_available = buy_button.is_enabled()

    logger.write_log(
        f"PRODUCT AVAILABLE: "
        f"{'PASS' if product_available else 'FAIL'}"
    )

    if not product_available:

        return print_result(
            "VKP-01",
            {
                "PRODUCT AVAILABLE": False,
                "VEND TX": False,
                "DISPENSING ANIMATION": False,
                "DISPLAY NOW DISPENSING": False,
                "DISPLAY PLS REMOVE PRODUCT": False,
                "DISPLAY BUCKET CLOSE": False
            }
        )

    # Capture log positions before clicking BUY.

    positions = {
        "app": logger.get_file_position(APP_LOG),
        "activity": logger.get_file_position(USER_ACTIVITY_LOG)
    }

    buy_button.click()

    logger.write_log("BUY BUTTON: CLICKED")

    # Verify dispensing animation.

    dispensing_animation = False

    try:

        expect(
            page.locator("#vending-animation-overlay")
        ).to_be_visible(timeout=10000)

        dispensing_animation = True

    except PlaywrightTimeoutError:

        dispensing_animation = False

    logger.write_log(
        f"DISPENSING ANIMATION: "
        f"{'PASS' if dispensing_animation else 'FAIL'}"
    )

    expected_tx = get_expected_vend_tx(SELECTION_ID)

    logger.write_log(
        f"EXPECTED VEND TX: {expected_tx}"
    )

    actual_tx = "NOT FOUND"
    display_lines = []

    start_time = time.time()

    while time.time() - start_time < 20:

        activity_logs = logger.read_new_logs(
            USER_ACTIVITY_LOG,
            positions["activity"]
        )

        combined_logs = "\n".join(activity_logs)

        frames = extract_frames(combined_logs)

        vend_txs = [
            item["frame"]
            for item in frames
            if (
                item["direction"] == "TX"
                and item["frame"].startswith(expected_tx)
            )
        ]

        if vend_txs:
            actual_tx = vend_txs[0]

        display_lines = [
            line for line in activity_logs
            if re.search(
                r"\[DISPLAY\]\s*x95\s*:",
                line,
                re.IGNORECASE
            )
        ]

        display_text = "\n".join(display_lines).upper()

        if (
            actual_tx != "NOT FOUND"
            and "NOW DISPENSING" in display_text
            and "PLS REMOVE PRODUCT" in display_text
            and "BUCKET CLOSE" in display_text
        ):

            break

        page.wait_for_timeout(500)

    logger.write_log(
        f"ACTUAL VEND TX: {actual_tx}"
    )

    vend_result = (
        actual_tx != "NOT FOUND"
        and actual_tx.startswith(expected_tx)
    )

    logger.write_log(
        f"DISPLAY x95 RESPONSES FOUND: {len(display_lines)}"
    )

    # Print actual display responses.

    for line in display_lines:

        logger.write_log(
            f"DISPLAY RESPONSE: {line.strip()}"
        )

    display_text = "\n".join(display_lines).upper()

    now_dispensing = "NOW DISPENSING" in display_text

    pls_remove_product = "PLS REMOVE PRODUCT" in display_text

    bucket_close = "BUCKET CLOSE" in display_text

    return print_result(
        "VKP-01",
        {
            "PRODUCT AVAILABLE": product_available,
            "VEND TX": vend_result,
            "DISPENSING ANIMATION": dispensing_animation,
            "DISPLAY x95 - NOW DISPENSING": now_dispensing,
            "DISPLAY x95 - PLS REMOVE PRODUCT": pls_remove_product,
            "DISPLAY x95 - BUCKET CLOSE": bucket_close
        }
    )


# ============================================================
# 7. VKP-02 - STATUS TEST
# ============================================================

def verify_status_pairs(frames):

    pairs = []

    for index, item in enumerate(frames):

        if (
            item["direction"] == "TX"
            and item["frame"] == EXPECTED_STATUS_TX
        ):

            for next_item in frames[index + 1:]:

                if next_item["direction"] == "TX":
                    break

                if (
                    next_item["direction"] == "RX"
                    and next_item["frame"] == EXPECTED_STATUS_RX
                ):

                    pairs.append({
                        "tx": item["frame"],
                        "rx": next_item["frame"]
                    })

                    break

    return pairs


def test_vkp_02(page):

    logger.write_log("")
    logger.write_log("========== VKP-02 STATUS TEST ==========")

    position = logger.get_file_position(USER_ACTIVITY_LOG)

    logger.write_log(
        "WAITING 6 SECONDS FOR STATUS REQUESTS"
    )

    page.wait_for_timeout(6000)

    activity_logs = logger.read_new_logs(
        USER_ACTIVITY_LOG,
        position
    )

    combined_logs = "\n".join(activity_logs)

    frames = extract_frames(combined_logs)

    status_pairs = verify_status_pairs(frames)

    logger.write_log(
        f"STATUS PAIRS FOUND: {len(status_pairs)}"
    )

    if status_pairs:

        # Display only one TX and one RX in the output.

        logger.write_log(
            f"STATUS TX: {status_pairs[0]['tx']}"
        )

        logger.write_log(
            f"STATUS RX: {status_pairs[0]['rx']}"
        )

    else:

        logger.write_log("STATUS TX: NOT FOUND")
        logger.write_log("STATUS RX: NOT FOUND")

    return print_result(
        "VKP-02",
        {
            "THREE STATUS TX/RX PAIRS":
                len(status_pairs) >= 3
        }
    )


# ============================================================
# 8. VKP-03 - DISPLAY TEST
# ============================================================

def test_vkp_03(page):

    logger.write_log("")
    logger.write_log("========== VKP-03 DISPLAY TEST ==========")

    position = logger.get_file_position(USER_ACTIVITY_LOG)

    logger.write_log(
        "WAITING FOR DISPLAY TX AND RESPONSE"
    )

    display_tx_found = False
    display_response = None

    start_time = time.time()

    while time.time() - start_time < 10:

        activity_logs = logger.read_new_logs(
            USER_ACTIVITY_LOG,
            position
        )

        for line in activity_logs:

            frames = extract_frames(line)

            if not display_tx_found:

                for item in frames:

                    if (
                        item["direction"] == "TX"
                        and item["frame"] == EXPECTED_DISPLAY_TX
                    ):

                        display_tx_found = True

                        logger.write_log(
                            f"DISPLAY TX: {item['frame']}"
                        )

                        break

            elif re.search(
                r"\[DISPLAY\]\s*x95\s*:",
                line,
                re.IGNORECASE
            ):

                display_response = line
                break

        if display_response:
            break

        position = logger.get_file_position(USER_ACTIVITY_LOG)

        page.wait_for_timeout(500)

    if display_response:

        logger.write_log(
            f"DISPLAY RESPONSE: {display_response.strip()}"
        )

    elif display_tx_found:

        logger.write_log(
            "DISPLAY RESPONSE: NOT FOUND AFTER TX"
        )

    else:

        logger.write_log("DISPLAY TX: NOT FOUND")
        logger.write_log("DISPLAY RESPONSE: NOT VERIFIED")

    return print_result(
        "VKP-03",
        {
            "DISPLAY TX 1A": display_tx_found,
            "DISPLAY RESPONSE x95 AFTER TX":
                display_response is not None
        }
    )


# ============================================================
# 9. VKP-04 - CANCEL TEST
# ============================================================

def test_vkp_04(page):

    logger.write_log("")
    logger.write_log("========== VKP-04 CANCEL TEST ==========")

    logger.write_log(
        f"CANCEL SELECTION ID: {CANCEL_SELECTION_ID}"
    )

    enter_selection(
        page,
        CANCEL_SELECTION_ID
    )

    page.wait_for_timeout(5000)

    buy_button = page.locator(BUY_BUTTON)

    product_available = buy_button.is_enabled()

    logger.write_log(
        f"PRODUCT AVAILABLE: "
        f"{'PASS' if product_available else 'FAIL'}"
    )

    if not product_available:

        return print_result(
            "VKP-04",
            {
                "PRODUCT AVAILABLE": False,
                "COMPLETE CANCEL TX": False
            }
        )

    position = logger.get_file_position(USER_ACTIVITY_LOG)

    cancel_button = page.locator(CANCEL_BUTTON)

    cancel_button.click()

    logger.write_log("CANCEL BUTTON: CLICKED")

    actual_tx = "NOT FOUND"

    start_time = time.time()

    while time.time() - start_time < 15:

        activity_logs = logger.read_new_logs(
            USER_ACTIVITY_LOG,
            position
        )

        combined_logs = "\n".join(activity_logs)

        frames = extract_frames(combined_logs)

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

    logger.write_log(
        f"EXPECTED CANCEL TX: {EXPECTED_CANCEL_TX}"
    )

    logger.write_log(
        f"ACTUAL CANCEL TX: {actual_tx}"
    )

    return print_result(
        "VKP-04",
        {
            "PRODUCT AVAILABLE": product_available,
            "COMPLETE CANCEL TX":
                actual_tx == EXPECTED_CANCEL_TX
        }
    )


# ============================================================
# 10. MAIN AUTOMATION
# ============================================================

def main():

    logger.write_log("")
    logger.write_log("====================================")
    logger.write_log("KEYPAD MODE AUTOMATION STARTED")
    logger.write_log("====================================")

    test_results = {
        "VKP-01": None,
        "VKP-02": None,
        "VKP-03": None,
        "VKP-04": None
    }

    with sync_playwright() as p:

        browser = p.chromium.launch(headless=False)

        page = browser.new_page(
            viewport={"width": 800, "height": 1000}
        )

        try:

            open_customer_screen(page)

            logger.write_log("WAITING FOR KEYPAD MODE SCREEN")

            page.wait_for_timeout(2000)

            logger.write_log("KEYPAD MODE SCREEN OPENED")

            test_results["VKP-01"] = test_vkp_01(page)

            test_results["VKP-02"] = test_vkp_02(page)

            test_results["VKP-03"] = test_vkp_03(page)

            test_results["VKP-04"] = test_vkp_04(page)

        except Exception as error:

            logger.write_log(
                f"AUTOMATION ERROR: {error}"
            )

        finally:

            print_final_summary(test_results)

            logger.write_log(
                "KEYPAD MODE AUTOMATION COMPLETED"
            )

            page.wait_for_timeout(2000)

            browser.close()

            logger.write_log("BROWSER CLOSED")


if __name__ == "__main__":
    logger.start_run(config.LOG_DIRECTORY)
    main()
