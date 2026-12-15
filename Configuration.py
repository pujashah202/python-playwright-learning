
from playwright.sync_api import sync_playwright

import config
import ast
from utils import automation_utils


class ConfigurationTest:

    def __init__(self):

        self.url = "http://127.0.0.1:5000/service/configuration"

        self.playwright = None
        self.browser = None
        self.page = None

        # Log positions
        self.app_log_position = 0
        self.tx_log_position = 0

    # =========================================
    # OPEN BROWSER
    # =========================================

    def setup(self):

        self.playwright = sync_playwright().start()

        self.browser = self.playwright.chromium.launch(
            headless=False
        )

        self.page = self.browser.new_page(
            viewport={
                "width": 800,
                "height": 1280
            }
        )

        self.page.goto(
            self.url,
            wait_until="domcontentloaded"
        )

        self.page.wait_for_timeout(1000)

        print("CONFIGURATION PAGE OPENED")

    # =========================================
    # SAVE LOG POSITIONS
    # =========================================

    def get_log_positions(self):

        with open(config.APP_LOG, "r") as file:

            file.seek(0, 2)
            self.app_log_position = file.tell()

        with open(config.USER_ACTIVITY_LOG, "r") as file:

            file.seek(0, 2)
            self.tx_log_position = file.tell()

        print("LOG POSITIONS SAVED")

    # =========================================
    # CHANGE LANGUAGE
    # =========================================

    def change_language(self, language):

        language_button = self.page.locator(
            config.LANGUAGE_BUTTON
        )

        current_language = language_button.inner_text().strip()

        print(f"CURRENT LANGUAGE: {current_language}")

        if current_language != language:

            language_button.click()

            new_language = language_button.inner_text().strip()

            print(f"NEW LANGUAGE: {new_language}")

            if new_language == language:
                print("LANGUAGE: PASS")
            else:
                print("LANGUAGE: FAIL")

        else:

            print(f"LANGUAGE IS ALREADY {language}")

    # =========================================
    # CHANGE MULTI PRICE
    # =========================================

    def change_toggle(self, button_selector, expected_value, button_name):

        button = self.page.locator(button_selector)

        current_value = button.inner_text().strip().upper()

        print(f"CURRENT {button_name}: {current_value}")

        if current_value != expected_value.upper():

            button.click()

            new_value = button.inner_text().strip().upper()

            print(f"NEW {button_name}: {new_value}")

            if new_value == expected_value.upper():
                print(f"{button_name}: PASS")
            else:
                print(f"{button_name}: FAIL")

        else:

            print(f"{button_name} IS ALREADY {expected_value.upper()}")

    # =========================================
    # CHANGE MIS AUTO RESET
    # =========================================

    def change_mis_auto_reset(self, expected_value):

        mis_auto_reset_button = self.page.locator(
            config.MIS_AUTO_RESET_BUTTON
        )

        current_mis_auto_reset = mis_auto_reset_button.inner_text().strip()

        print(f"CURRENT MIS AUTO RESET: {current_mis_auto_reset}")

        if current_mis_auto_reset != expected_value:

            mis_auto_reset_button.click()

            print(f"MIS AUTO RESET CHANGED TO: {expected_value}")

        else:

            print(f"MIS AUTO RESET IS ALREADY {expected_value}")

    # =========================================
    # CHANGE CUSTOMER OVER PAY
    # =========================================

    def change_customer_over_pay(self, expected_value):

        customer_over_pay_button = self.page.locator(
            config.CUSTOMER_OVER_PAY_BUTTON
        )

        current_customer_over_pay = customer_over_pay_button.inner_text().strip()

        print(f"CURRENT CUSTOMER OVER PAY: {current_customer_over_pay}")

        if current_customer_over_pay != expected_value:

            customer_over_pay_button.click()

            print(f"CUSTOMER OVER PAY CHANGED TO: {expected_value}")

        else:

            print(f"CUSTOMER OVER PAY IS ALREADY {expected_value}")

    # =========================================
    # CHANGE SAVE CREDIT TIMER
    # =========================================

    def change_save_credit_timer(self, expected_value):

        save_credit_timer_button = self.page.locator(
            config.SAVE_CREDIT_TIMER_BUTTON
        )

        current_save_credit_timer = save_credit_timer_button.inner_text().strip()

        print(f"CURRENT SAVE CREDIT TIMER: {current_save_credit_timer}")

        if current_save_credit_timer != expected_value:

            save_credit_timer_button.click()

            print(f"SAVE CREDIT TIMER CHANGED TO: {expected_value}")

        else:

            print(f"SAVE CREDIT TIMER IS ALREADY {expected_value}")

    # =========================================
    # CHANGE FORCE VEND
    # =========================================

    def change_force_vend(self, expected_value):

        force_vend_button = self.page.locator(
            config.FORCE_VEND_BUTTON
        )

        current_force_vend = force_vend_button.inner_text().strip()

        print(f"CURRENT FORCE VEND: {current_force_vend}")

        if current_force_vend != expected_value:

            force_vend_button.click()

            print(f"FORCE VEND CHANGED TO: {expected_value}")

        else:

            print(f"FORCE VEND IS ALREADY {expected_value}")

    # =========================================
    # CHANGE MULTI VEND
    # =========================================

    def change_multi_vend(self, expected_value):

        multi_vend_button = self.page.locator(
            config.MULTI_VEND_BUTTON
        )

        current_multi_vend = multi_vend_button.inner_text().strip()

        print(f"CURRENT MULTI VEND: {current_multi_vend}")

        if current_multi_vend != expected_value:

            multi_vend_button.click()

            print(f"MULTI VEND CHANGED TO: {expected_value}")

        else:

            print(f"MULTI VEND IS ALREADY {expected_value}")

    # =========================================
    # CHANGE DENY ESCROW
    # =========================================

    def change_deny_escrow(self, expected_value):

        deny_escrow_button = self.page.locator(
            config.DENY_ESCROW_BUTTON
        )

        current_deny_escrow = deny_escrow_button.inner_text().strip()

        print(f"CURRENT DENY ESCROW: {current_deny_escrow}")

        if current_deny_escrow != expected_value:

            deny_escrow_button.click()

            print(f"DENY ESCROW CHANGED TO: {expected_value}")

        else:

            print(f"DENY ESCROW IS ALREADY {expected_value}")

    # =========================================
    # CHANGE MIS AUTO RESET DEX
    # =========================================

    def change_mis_auto_reset_dex(self, expected_value):

        mis_auto_reset_dex_button = self.page.locator(
            config.MIS_AUTO_RESET_DEX_BUTTON
        )

        current_mis_auto_reset_dex = mis_auto_reset_dex_button.inner_text().strip()

        print(f"CURRENT MIS AUTO RESET DEX: {current_mis_auto_reset_dex}")

        if current_mis_auto_reset_dex != expected_value:

            mis_auto_reset_dex_button.click()

            print(f"MIS AUTO RESET DEX CHANGED TO: {expected_value}")

        else:

            print(f"MIS AUTO RESET DEX IS ALREADY {expected_value}")

    # =========================================
    # CHANGE DOUBLE TALK
    # =========================================

    def change_double_talk(self, expected_value):

        double_talk_button = self.page.locator(
            config.DOUBLE_TALK_BUTTON
        )

        current_double_talk = double_talk_button.inner_text().strip()

        print(f"CURRENT DOUBLE TALK: {current_double_talk}")

        if current_double_talk != expected_value:

            double_talk_button.click()

            print(f"DOUBLE TALK CHANGED TO: {expected_value}")

        else:

            print(f"DOUBLE TALK IS ALREADY {expected_value}")

    # =========================================
    # CHANGE SET NUMBER OF TRAYS
    # =========================================

    def change_set_num_trays(self, expected_value):

        set_num_trays_button = self.page.locator(
            config.SET_NUM_TRAYS_BUTTON
        )

        current_set_num_trays = set_num_trays_button.inner_text().strip()

        print(f"CURRENT SET NUMBER OF TRAYS: {current_set_num_trays}")

        if current_set_num_trays != expected_value:

            set_num_trays_button.click()

            print(f"SET NUMBER OF TRAYS CHANGED TO: {expected_value}")

        else:

            print(f"SET NUMBER OF TRAYS IS ALREADY {expected_value}")

    # =========================================
    # CHANGE DEX VERSION
    # =========================================

    def change_dex_version(self, expected_value):

        dex_version_button = self.page.locator(
            config.DEX_VERSION_BUTTON
        )

        dex_options = ["TRADE", "COKE", "PEPSI"]

        current_dex_version = dex_version_button.inner_text().strip().upper()

        expected_value = expected_value.upper()

        print(f"CURRENT DEX VERSION: {current_dex_version}")

        if expected_value not in dex_options:

            print("INVALID DEX VERSION")
            return

        for i in range(len(dex_options)):

            if current_dex_version == expected_value:

                print("DEX VERSION: PASS")
                return

            dex_version_button.click()

            current_dex_version = dex_version_button.inner_text().strip().upper()

            print(f"NEW DEX VERSION: {current_dex_version}")

        if current_dex_version == expected_value:

            print("DEX VERSION: PASS")

        else:

            print("DEX VERSION: FAIL")

    # =========================================
    # SAVE CONFIGURATION
    # =========================================

    def save_configuration(self):

        save_button = self.page.locator(
            config.SAVE_CONFIGURATION_BUTTON
        )

        save_button.click()

        print("SAVE CONFIGURATION CLICKED")

    # =========================================
    # VERIFY CONFIGURATION TX
    # =========================================

    def verify_configuration_tx(self):

        with open(config.USER_ACTIVITY_LOG, "r") as file:

            file.seek(self.tx_log_position)
            new_lines = file.readlines()

        tx_found = False

        print("\n========== CONFIGURATION TX VERIFICATION ==========")

        for line in new_lines:

            if "TX" in line and "AA 00 19 0F" in line:

                print("ACTUAL TX:", line.strip())

                tx_found = True

        if tx_found:

            print("CONFIGURATION TX: PASS")

        else:

            print("CONFIGURATION TX: FAIL - NOT FOUND")

        return tx_found

    # =========================================
    # GET LATEST CONFIGURATION DATA
    # =========================================

    # def get_latest_configuration_data(self):

    #     with open(config.APP_LOG, "r") as file:
    #         print(f"READING APP LOG FROM POSITION: {self.app_log_position}")
    #         file.seek(self.app_log_position)
    #         new_lines = file.readlines()
    #     for line in reversed(new_lines):

    #         if "latestConfigurationData" in line:

    #             data_text = line.split(
    #                 "latestConfigurationData", 1
    #             )[1].strip()

    #             start = data_text.find("{")

    #             if start == -1:
    #                 continue

    #             try:

    #                 configuration_data = ast.literal_eval(
    #                     data_text[start:]
    #                 )

    #                 return configuration_data

    #             except (ValueError, SyntaxError):

    #                 print("COULD NOT READ CONFIGURATION DATA")
    #                 return None

    #     print("NEW CONFIGURATION DATA NOT FOUND")

    #     return None


    def get_latest_configuration_data(self):

        with open(config.APP_LOG, "r") as file:

            file.seek(0)
            new_lines = file.readlines()

        for line in reversed(new_lines):

            if "latestConfigurationData" in line:

                data_text = line.split(
                    "latestConfigurationData", 1
                )[1].strip()

                start = data_text.find("{")

                if start == -1:
                    continue

                try:

                    configuration_data = ast.literal_eval(
                        data_text[start:]
                    )

                    return configuration_data

                except (ValueError, SyntaxError):

                    print("COULD NOT READ CONFIGURATION DATA")
                    return None

        print("CONFIGURATION DATA NOT FOUND")

        return None

    # =========================================
    # VERIFY APP BUFFER
    # =========================================

    def verify_app_buffer(self, expected_configuration):

        actual_configuration = self.get_latest_configuration_data()

        if actual_configuration is None:

            print("APP BUFFER: FAIL")
            return False

        print("\n========== APP BUFFER VERIFICATION ==========")

        all_passed = True

        for key, expected_value in expected_configuration.items():

            actual_value = actual_configuration.get(key)

            print(f"\nSETTING: {key}")
            print(f"EXPECTED: {expected_value}")
            print(f"ACTUAL: {actual_value}")

            if str(actual_value).upper() == str(expected_value).upper():

                print(f"{key}: PASS")

            else:

                print(f"{key}: FAIL")
                all_passed = False

        if all_passed:

            print("\nAPP BUFFER: PASS")

        else:

            print("\nAPP BUFFER: FAIL")

        return all_passed

    # =========================================
    # CLOSE BROWSER
    # =========================================

    def close(self):

        if self.browser:
            self.browser.close()

        if self.playwright:
            self.playwright.stop()

        print("BROWSER CLOSED")

    # =========================================
    # RUN
    # =========================================

    def run(self):

        try:

            self.setup()

            # SAVE CURRENT LOG POSITIONS
            self.get_log_positions()

            # LANGUAGE
            self.change_language("Spanish")

            # MULTI PRICE
            self.change_toggle(
                config.MULTI_PRICE_BUTTON,
                "ON",
                "MULTI PRICE"
            )

            # MIS AUTO RESET
            self.change_mis_auto_reset("Off")

            # CUSTOMER OVER PAY
            self.change_customer_over_pay("On")

            # SAVE CREDIT TIMER
            self.change_save_credit_timer("Off")

            # FORCE VEND
            self.change_force_vend("On")

            # MULTI VEND
            self.change_multi_vend("Off")

            # DENY ESCROW
            self.change_deny_escrow("On")

            # MIS AUTO RESET DEX
            self.change_mis_auto_reset_dex("Off")

            # DOUBLE TALK
            self.change_double_talk("On")

            # SET NUMBER OF TRAYS
            self.change_set_num_trays("Off")

            # DEX VERSION
            self.change_dex_version("COKE")

            # EXPECTED CONFIGURATION
            expected_configuration = {

                "language": "Spanish",
                "multi_price": "On",
                "mis_auto_reset": "Off",
                "customer_overpay": "On",
                "save_credit_timer": "Off",
                "force_vend": "On",
                "multi_vend": "Off",
                "deny_escrow": "On",
                "mis_auto_reset_w_dex": "Off",
                "double_talk": "On",
                "set_num_trays": "Off",
                "dex_version": "COKE"
            }

            # SAVE CONFIGURATION
            self.save_configuration()

            # WAIT FOR LOGS TO UPDATE
            self.page.wait_for_timeout(1000)

            # VERIFY TX
            tx_result = self.verify_configuration_tx()

            # VERIFY APP BUFFER
            app_result = self.verify_app_buffer(
                expected_configuration
            )

            # FINAL RESULT
            print("\n========== CONFIGURATION TEST RESULT ==========")

            if tx_result and app_result:

                print("CONFIGURATION TEST: PASS")

            else:

                print("CONFIGURATION TEST: FAIL")

            # WAIT 3 SECONDS BEFORE CLOSING
            self.page.wait_for_timeout(3000)

        except Exception as error:

            print(f"ERROR: {error}")

        finally:

            self.close()


# =========================================
# MAIN FUNCTION
# =========================================

def main():

    test = ConfigurationTest()

    test.run()


if __name__ == "__main__":

    main()
