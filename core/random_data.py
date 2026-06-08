"""
Lightweight helpers for generating unique test values.
No external libraries — built on uuid, random, and datetime only.

Usage:
    from core.random_data import (
        unique_name, unique_email, unique_phone, unique_postal_code,
        unique_license_number, unique_passport_number, unique_id_number,
        date_of_birth, past_date, future_date,
        card_number, card_expiry_year,
    )
"""
import random
import uuid
from datetime import date, datetime, timedelta


def _short_id() -> str:
    return uuid.uuid4().hex[:6]


# ── Identity ───────────────────────────────────────────────────────────────────

def unique_name(prefix: str = "Test") -> str:
    """Unique display name with a readable prefix."""
    return f"{prefix} {_short_id()}"


def unique_first_name() -> str:
    names = ["James", "Emily", "Daniel", "Sarah", "Michael", "Laura", "David", "Jessica"]
    return random.choice(names)


def unique_last_name() -> str:
    names = ["Thompson", "Mitchell", "Anderson", "Williams", "Taylor", "Brown", "Wilson", "Davis"]
    return random.choice(names)


def unique_email(domain: str = "assertflow.test") -> str:
    """Unique email address that will never clash with real data."""
    return f"test_{_short_id()}@{domain}"


def unique_phone() -> str:
    """Random Canadian-format phone number."""
    area   = random.randint(200, 999)
    prefix = random.randint(100, 999)
    line   = random.randint(1000, 9999)
    return f"+1 {area}-{prefix}-{line}"


def unique_code(prefix: str = "") -> str:
    """Short alphanumeric code — useful for reference numbers, slugs, etc."""
    uid = _short_id()
    return f"{prefix}-{uid}" if prefix else uid


# ── Canadian Address ───────────────────────────────────────────────────────────

def unique_postal_code() -> str:
    """Random valid Canadian postal code (Ontario range)."""
    # Ontario postal codes begin with K, L, M, N, or P
    first   = random.choice("KLMNP")
    digit1  = random.randint(0, 9)
    letter1 = random.choice("ABCEGHJKLMNPRSTVWXYZ")
    digit2  = random.randint(0, 9)
    letter2 = random.choice("ABCEGHJKLMNPRSTVWXYZ")
    digit3  = random.randint(0, 9)
    return f"{first}{digit1}{letter1} {digit2}{letter2}{digit3}"


def unique_street() -> str:
    numbers = [str(random.randint(1, 9999))]
    streets = ["Main St", "King St W", "Queen St E", "Yonge St",
               "Bay St", "Bloor St W", "Dundas St E", "College St"]
    return f"{random.choice(numbers)} {random.choice(streets)}"


# ── Documents ──────────────────────────────────────────────────────────────────

def unique_license_number() -> str:
    """Ontario-style driver's license (letter block + digits)."""
    letters = ''.join(random.choices("ABCDEFGHJKLMNPRSTUVWXYZ", k=4))
    digits  = ''.join(random.choices("0123456789", k=9))
    return f"{letters}{digits}"


def unique_passport_number() -> str:
    """Canadian passport format: 2 letters + 6 digits."""
    letters = ''.join(random.choices("ABCDEFGHJKLMNPRSTUVWXYZ", k=2))
    digits  = ''.join(random.choices("0123456789", k=6))
    return f"{letters}{digits}"


def unique_id_number() -> str:
    """Generic government ID number."""
    return ''.join(random.choices("0123456789", k=9))


def unique_policy_number() -> str:
    """Insurance policy number."""
    return f"POL-{_short_id().upper()}"


# ── Dates ──────────────────────────────────────────────────────────────────────

def date_of_birth(age: int = 30) -> str:
    """Return a date of birth for a person of given age (YYYY-MM-DD)."""
    dob = date.today() - timedelta(days=age * 365 + random.randint(0, 364))
    return dob.isoformat()


def past_date(years: int = 5) -> str:
    """Return a date in the past (YYYY-MM-DD)."""
    d = date.today() - timedelta(days=years * 365 + random.randint(0, 30))
    return d.isoformat()


def future_date(years: int = 2) -> str:
    """Return a date in the future (YYYY-MM-DD)."""
    d = date.today() + timedelta(days=years * 365 + random.randint(0, 30))
    return d.isoformat()


def future_datetime(days: int = 1) -> str:
    """
    Return a future datetime string (YYYY-MM-DDTHH:MM:SS).
    Use increasing day offsets to guarantee ordering:
        start = future_datetime(days=1)
        end   = future_datetime(days=2)
    """
    dt = datetime.now() + timedelta(
        days=days,
        hours=random.randint(6, 20),
        minutes=random.randint(0, 59),
        seconds=random.randint(0, 59),
    )
    return dt.strftime("%Y-%m-%dT%H:%M:%S")


# ── Credit Card (test values only) ────────────────────────────────────────────

def card_number(card_type: str = "visa") -> str:
    """
    Return a well-known test card number for the given type.
    These are industry-standard test numbers — not real cards.
    """
    test_cards = {
        "visa":       "4111111111111111",
        "mastercard": "5555555555554444",
        "amex":       "378282246310005",
    }
    return test_cards.get(card_type.lower(), "4111111111111111")


def card_expiry_year(years_ahead: int = 3) -> int:
    """Return a future expiry year as an integer."""
    return date.today().year + years_ahead


def card_expiry_month() -> int:
    """Return a random expiry month (1–12)."""
    return random.randint(1, 12)


def card_cvn(card_type: str = "visa") -> str:
    """Return a test CVN/CVV (3 digits for Visa/MC, 4 for Amex)."""
    length = 4 if card_type.lower() == "amex" else 3
    return ''.join(random.choices("0123456789", k=length))


# ── Vehicle ────────────────────────────────────────────────────────────────────

def random_vehicle_year() -> int:
    """Random model year between 2011 and the current year."""
    return random.randint(2011, date.today().year)


def random_color() -> str:
    """Common vehicle color."""
    colors = ["White", "Black", "Silver", "Gray", "Red",
              "Blue", "Brown", "Green", "Beige", "Orange"]
    return random.choice(colors)


def random_doors() -> int:
    """Typical vehicle door count."""
    return random.choice([2, 4])


def random_cylinders() -> int:
    """Typical engine cylinder count."""
    return random.choice([4, 6, 8])


def random_odometer() -> int:
    """Realistic odometer reading in km."""
    return random.randint(5_000, 150_000)


def random_vin() -> str:
    """
    Random 17-character VIN.
    Uses valid VIN characters (excludes I, O, Q per ISO 3779).
    """
    chars = "ABCDEFGHJKLMNPRSTUVWXYZ0123456789"
    return ''.join(random.choices(chars, k=17))


def random_license_plate() -> str:
    """Ontario-style licence plate: 4 letters + 3 digits (e.g. ABCD 123)."""
    letters = ''.join(random.choices("ABCDEFGHIJKLMNOPQRSTUVWXYZ", k=4))
    digits  = ''.join(random.choices("0123456789", k=3))
    return f"{letters} {digits}"


def random_amount(min_val: float = 15_000, max_val: float = 60_000) -> float:
    """Random monetary amount rounded to 2 decimal places."""
    return round(random.uniform(min_val, max_val), 2)
