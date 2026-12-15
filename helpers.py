
import sqlite3
import re
import config


# =========================================
# GET PRODUCT INFORMATION FROM DATABASE
# =========================================

def get_product(selection_id):

    connection = sqlite3.connect(config.DB_PATH)
    connection.row_factory = sqlite3.Row

    cursor = connection.cursor()

    cursor.execute(
        "SELECT * FROM items WHERE selection_id = ?",
        (selection_id,)
    )

    product = cursor.fetchone()
    connection.close()

    return dict(product) if product else None


# =========================================
# CONFIGURATION TX BUILDER
# =========================================

def get_expected_tx(language, dex_version):

    from config import LANGUAGE_VALUES, DEX_VALUES

    payload = ["00"] * 15

    payload[10] = LANGUAGE_VALUES[language]
    payload[11] = DEX_VALUES[dex_version]

    expected_tx = ["AA", "00", "19", "0F"] + payload

    return " ".join(expected_tx)


# =========================================
# EXTRACT CONFIGURATION TX
# =========================================

def extract_configuration_tx(log_text):

    if isinstance(log_text, list):
        log_text = "\n".join(log_text)

    pattern = (
        r"TX\s*(?:→|->)\s*:?\s*"
        r"(AA(?:\s+[0-9A-Fa-f]{2}){20})"
    )

    matches = re.findall(
        pattern,
        log_text,
        re.IGNORECASE
    )

    for tx in reversed(matches):

        tx_bytes = tx.upper().split()

        if len(tx_bytes) == 21 and tx_bytes[2] == "19":
            return " ".join(tx_bytes)

    return None


# =========================================
# VERIFY CONFIGURATION TX
# =========================================

def verify_configuration_tx(actual_tx, expected_tx):

    if not actual_tx:
        return False

    actual_bytes = actual_tx.upper().split()
    expected_bytes = expected_tx.upper().split()

    # Ignore the final two CRC bytes
    actual_bytes = actual_bytes[:-2]

    return actual_bytes == expected_bytes
