# AssertFlow

REST API test framework for the **AiRento Backend**.  
Built with Python · pytest · httpx · Async

---

## What is AssertFlow?

AssertFlow is a structured API test suite designed to be readable by every QA engineer — not just Python developers. Each test file reads like a plain description of what is being tested, with all request data visible directly in the script.

---

## Project Structure

```
assert-flow/
│
├── core/                        # Shared building blocks
│   ├── api.py                   # HTTP verbs: create, get_one, get_all, update, patch, remove
│   ├── assertions.py            # Human-readable assertion helpers
│   ├── auth.py                  # JWT login — runs once per session
│   ├── client.py                # Builds httpx clients with auth headers
│   ├── code.py                  # Common code generator (get_code)
│   ├── config.py                # Reads settings from .env
│   ├── random_data.py           # Unique test data generators
│   ├── store.py                 # Persistent ID store (.test_store.json)
│   └── vehicle.py               # Vehicle catalog helpers (make, model, type)
│
├── factories/
│   └── base.py                  # ResourceRegistry — auto-cleanup after each test
│
├── tests/
│   ├── test_data/               # Run once per environment — creates base data
│   │   ├── 01_locations.py
│   │   ├── 02_drivers.py
│   │   └── ...
│   ├── basic_flow/              # Re-runnable — tests core CRUD flows per service
│   │   ├── 01_customers.py
│   │   ├── 02_vehicles.py
│   │   └── ...
│   └── e2e/                     # Re-runnable — tests flows that span multiple services
│
├── conftest.py                  # Session fixtures: clients, store, registry
├── .env                         # Your environment config (not committed)
├── .env.example                 # Template — copy this to .env
├── .test_store.json             # Auto-generated — stores IDs from test_data runs
├── Makefile                     # One-command runners
└── pyproject.toml               # Dependencies and pytest config
```

---

## Keywords

| Term | What it means |
|---|---|
| `clients` | Session-scoped httpx clients for each microservice (`clients.customer`, `clients.booking`, etc.) |
| `store` | Persistent ID store — saves IDs from `test_data` to `.test_store.json` so they survive between runs |
| `registry` | Auto-cleanup — any resource created with `registry=registry` is deleted after the test finishes |
| `create()` | POST to an endpoint. Returns the response body (usually an integer ID) |
| `get_one()` | GET a single resource by endpoint path |
| `get_all()` | GET a collection, with optional query parameters |
| `update()` | PUT to an endpoint |
| `patch()` | PATCH to an endpoint |
| `remove()` | DELETE from an endpoint |
| `get_code()` | Fetches a generated entity code from the API before creation |
| `ensure()` | Used in `test_data` — creates only if not already in store |
| `assert_true()` | Asserts a condition with a plain English failure message |
| `assert_equal()` | Asserts two values are equal |
| `assert_ok()` | Asserts HTTP 200 |
| `assert_created()` | Asserts HTTP 201 |

---

## Writing a Test Script

### Basic structure

```python
from core.api import create, get_one
from core.assertions import assert_true, assert_equal
from core.random_data import unique_name, unique_email, unique_phone


async def test_create_something(clients, registry):
    """One sentence describing what this test verifies."""

    resource_id = await create(clients.booking, '/bookings', {
        "name":  unique_name("Booking"),
        "email": unique_email(),
        "phone": unique_phone(),
    }, registry=registry)

    assert_true(resource_id > 0, "Booking ID should be a positive integer")
```

### Rules
- **`test_data/`** — use fixed, meaningful data. Do NOT use `registry`. Data must persist.
- **`basic_flow/` and `e2e/`** — always use random data helpers. Always pass `registry=registry`.
- Every test function must start with `test_`.
- The docstring becomes the test name in the HTML report — write it clearly.

---

## How to Save IDs (test_data scripts)

Use `store.save(key, value)` after creating a resource. The ID is immediately written to `.test_store.json`.

```python
async def test_setup_location(clients, store):
    """Creates base location data. Run once per environment."""

    location_id = await create(clients.location, '/locations', {
        "name": "Maple Leaf Car Rentals – Downtown Toronto",
        ...
    })

    store.save("location_1", location_id)   # ← saved to .test_store.json
```

**Key naming convention:** `{entity}_{number}` — e.g. `location_1`, `vendor_2`, `customer_1`

---

## How to Use Saved IDs Later

Use `store.get(key)` in any test. Works even when running `basic_flow` or `e2e` independently — as long as `.test_store.json` exists from a previous `test_data` run.

```python
async def test_create_vehicle(clients, store, registry):
    vendor_id             = store.get("vendor_1")
    insurance_provider_id = store.get("insurance_provider_1")

    vehicle_id = await create(clients.asset, '/vehicles', {
        "vendorId": vendor_id,
        ...
    }, registry=registry)
```

If the key is missing, the test fails immediately with a clear message:
```
Store key 'vendor_1' not found.
→ Run test_data scripts first for this environment
→ Keys currently in store: ['location_1', 'driver_1']
```

---

## How to Get a Generated Code

Some entities require a server-generated code before creation. Use `get_code()`:

```python
from core.code import get_code

code = await get_code(clients.customer, '/customers/code', 'CUSTOMER')
code = await get_code(clients.asset,    '/vehicles/code',  'ASSET')
```

| Parameter | Description |
|---|---|
| `client` | The service client to use |
| `endpoint` | Code generation path on that service |
| `entity_type` | Entity type string sent in the request body |

---

## File Numbering

Files within each suite run in **alphabetical order**. Use numeric prefixes to control execution order:

```
01_locations.py    ← runs first
02_customers.py    ← runs second
03_vehicles.py     ← runs third
```

If a script has no dependency on another, any number is fine.

---

## How to Run

### Terminal (Makefile)

```bash
make test-data     # Run all test_data scripts (once per environment)
make basic-flow    # Run all basic_flow tests
make e2e           # Run all e2e tests
make all           # Run everything in order: test_data → basic_flow → e2e

# Run a single file
make file=tests/basic_flow/01_customers.py one
```

### PyCharm (one-click)

1. **Run → Edit Configurations → `+` → pytest**
2. Set **Additional Arguments** to the suite path:
   - `tests/test_data/` for test data
   - `tests/basic_flow/` for basic flow
   - `tests/e2e/` for e2e
3. Set **Working directory** to the project root
4. Select the `.venv` interpreter
5. Save and run with ▶

---

## Setup Guide (New Computer)

### 1. Prerequisites
- Python 3.9 or higher
- Git

### 2. Clone and enter the project
```bash
git clone <repository-url>
cd assert-flow
```

### 3. Create virtual environment
```bash
python3 -m venv .venv
source .venv/bin/activate        # macOS / Linux
.venv\Scripts\activate           # Windows
```

### 4. Install dependencies
```bash
pip install httpx pydantic pydantic-settings pytest pytest-asyncio pytest-html
```

### 5. Configure environment
```bash
cp .env.example .env
```
Open `.env` and fill in the real values for the target environment:

```env
AUTH_URL=https://api.irentosoft.com:XXXXX
AUTH_EMAIL=your@email.com
AUTH_PASSWORD=yourpassword

VEHICLE_CATALOG_URL=https://api.irentosoft.com:44351
LOOKUP_URL=https://api.irentosoft.com:44360
ASSET_URL=https://api.irentosoft.com:44361
BOOKING_URL=https://api.irentosoft.com:44371
CONTRACT_URL=https://api.irentosoft.com:44372
AUTH_URL=https://api.irentosoft.com:44379
SECURITY_URL=https://api.irentosoft.com:44379
CLIENT_URL=https://api.irentosoft.com:44381
LOCATION_URL=https://api.irentosoft.com:44385
CUSTOMER_URL=https://api.irentosoft.com:44387

CLIENT_ID=13
```

### 6. Run test_data (first time only per environment)
```bash
make test-data
```
This creates the base data and saves IDs to `.test_store.json`.

### 7. Run the test suites
```bash
make basic-flow
make e2e
```

### 8. View the HTML report
Open `reports/report.html` in any browser.

---

## Adding a New Microservice

1. **`core/config.py`** — add the URL field:
   ```python
   booking_url: str
   ```

2. **`.env.example`** — add the placeholder:
   ```env
   BOOKING_URL=https://api.irentosoft.com:XXXXX
   ```

3. **`conftest.py`** — add to `Clients` NamedTuple and the `clients` fixture:
   ```python
   class Clients(NamedTuple):
       ...
       booking: httpx.AsyncClient

   # inside clients fixture:
   booking=build_client(cfg.booking_url, auth_token),
   ```

4. Add the real port to your `.env` and start writing tests using `clients.booking`.

---

## Common Random Data Helpers

```python
from core.random_data import (
    unique_first_name, unique_last_name,   # "James", "Thompson"
    unique_email,                          # "test_a3f8c1@assertflow.test"
    unique_phone,                          # "+1 416-374-8821"
    unique_postal_code,                    # "M5B 2L7"  (Ontario)
    unique_street,                         # "4521 King St W"
    unique_license_number,                 # "ABCD123456789"
    unique_passport_number,                # "AB123456"
    unique_id_number,                      # "482910573"
    unique_policy_number,                  # "POL-a3f8c1"
    date_of_birth,                         # "1994-05-12"  (age=30)
    past_date,                             # "2019-05-01"  (years=5)
    future_date,                           # "2027-05-01"  (years=2)
    random_vehicle_year,                   # 2019
    random_color,                          # "Silver"
    random_vin,                            # "A3FGH8J2K4L5M6N7P"
    random_license_plate,                  # "ABCD 123"
    random_amount,                         # 32541.75
)
```

---

## Microservice Port Reference

| Service | Config Key | Port |
|---|---|---|
| Auth | `AUTH_URL` | 44379 |
| Customer | `CUSTOMER_URL` | 44387 |
| Contract | `CONTRACT_URL` | 44372 |
| Asset | `ASSET_URL` | 44361 |
| Security | `SECURITY_URL` | 44379 |
| Booking | `BOOKING_URL` | 44371 |
| Client | `CLIENT_URL` | 44381 |
| Location | `LOCATION_URL` | 44385 |
| Lookup | `LOOKUP_URL` | 44360 |
| Vehicle Catalog | `VEHICLE_CATALOG_URL` | 44351 |

---

## Debugging Tips

**See full request/response on failure**  
All API errors automatically include the response body — no extra setup needed.

**Print the payload before sending**  
Add temporarily to any test:
```python
import json
print(json.dumps(payload, indent=2, default=str))
```

**Run with live output**  
```bash
pytest tests/basic_flow/01_customers.py -s -v
```

**Check what IDs are currently in the store**  
```bash
cat .test_store.json
```

**Test_data already ran but I want to re-run one script**  
Delete the specific key from `.test_store.json` manually, then re-run that script only.
