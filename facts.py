"""Facts that appear on many pages. Change them here once.

Copy in services_data.py, locations_data.py and the guides uses the tokens
below instead of typing the figures, so a price change cannot be missed.
"""
PRICE_FROM, PRICE_FROM_NET = "£600", "£500 + VAT"

TOKENS = {
    "[[price]]": f"{PRICE_FROM} including VAT ({PRICE_FROM_NET})",
    "[[price_short]]": PRICE_FROM,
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
