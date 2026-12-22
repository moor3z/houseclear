"""Facts that appear on many pages. Change them here once.

Copy in services_data.py, locations_data.py and the guides uses the tokens
below instead of typing the figures, so a price change cannot be missed.
"""
PRICE_FROM, PRICE_FROM_NET = "£600", "£500 + VAT"      # whole-house clearances
PRICE_ITEM = "£48"                                     # one item, inc. VAT
PRICE_VAN_LOW, PRICE_VAN_HIGH = "£380", "£600"         # van loads, inc. VAT
SMALL_PRICES = f"Single items from {PRICE_ITEM}, van loads {PRICE_VAN_LOW} to {PRICE_VAN_HIGH}, including VAT"

# Waste carrier registrations, both held by Tidy Up Ltd
LICENCE_EA = "CBDU464597"     # Environment Agency (England)
LICENCE_NRW = "CBDU031438"    # Natural Resources Wales

TOKENS = {
    "[[price]]": f"{PRICE_FROM} including VAT ({PRICE_FROM_NET})",
    "[[price_short]]": PRICE_FROM,
    "[[item]]": PRICE_ITEM,
    "[[van_low]]": PRICE_VAN_LOW,
    "[[van_high]]": PRICE_VAN_HIGH,
    "[[licence_ea]]": LICENCE_EA,
    "[[licence_nrw]]": LICENCE_NRW,
}


def fill(obj):
    """Replace the tokens in every string of a nested dict/list/tuple."""
    if isinstance(obj, str):
        for token, value in TOKENS.items():
            obj = obj.replace(token, value)
        return obj
    if isinstance(obj, dict):
        return {k: fill(v) for k, v in obj.items()}
    if isinstance(obj, (list, tuple)):
        return type(obj)(fill(v) for v in obj)
    return obj
