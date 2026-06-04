import re
from utils.exceptions import InvalidNameError, InvalidAmountError


def validate_name(name: str) -> str:
    #min 2 letters
    if re.fullmatch(r"[A-Za-z]{2,}", name):
        return name
    raise InvalidNameError(name)


def validate_amount(amount: str) -> float:
    #positive amount
    if re.fullmatch(r"\d+(\.\d{1,2})?", amount) and float(amount) > 0:
        return float(amount)
    raise InvalidAmountError(amount)
