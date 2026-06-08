import json
from typing import Optional
from urllib.parse import parse_qsl

import httpx


# ── Request / Response logging ─────────────────────────────────────────────────

async def _log_request(request: httpx.Request) -> None:
    print(f"\n{'━' * 64}")
    print(f"  ► {request.method}  {request.url}")
    if request.content:
        content_type = request.headers.get("content-type", "")
        try:
            if "application/json" in content_type:
                # JSON payload — pretty-print resolved values
                body = json.loads(request.content)
                print(f"  Body:\n{json.dumps(body, indent=4)}")
            elif "application/x-www-form-urlencoded" in content_type:
                # Form data — parse and pretty-print as JSON for readability
                pairs = parse_qsl(request.content.decode("utf-8"))
                body  = dict(pairs)
                print(f"  Body:\n{json.dumps(body, indent=4)}")
            else:
                print(f"  Body: {request.content.decode('utf-8', errors='replace')}")
        except Exception:
            print(f"  Body: {request.content.decode('utf-8', errors='replace')}")
    else:
        print("  Body: (empty)")


async def _log_response(response: httpx.Response) -> None:
    await response.aread()          # ensure body is available before printing
    print(f"  ◄ Response [{response.status_code}]:", end=" ")
    try:
        print(json.dumps(response.json(), indent=4))
    except Exception:
        print(response.text or "(empty)")
    print(f"{'━' * 64}")


# ── Client factory ─────────────────────────────────────────────────────────────

def build_client(base_url: str, token: Optional[str] = None) -> httpx.AsyncClient:
    headers: dict[str, str] = {}
    if token:
        headers["Authorization"] = f"Bearer {token}"
    return httpx.AsyncClient(
        base_url=base_url,
        headers=headers,
        timeout=30.0,
        event_hooks={
            "request":  [_log_request],
            "response": [_log_response],
        },
    )
