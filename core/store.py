"""
Persistent store for saving resource IDs created by test_data scripts.

IDs are written to .test_store.json immediately on save() so they survive
between sessions and can be referenced any time.

test_data scripts  → store.save("location_1", location_id)
e2e scripts        → store.get("location_1")

Note: test_data is designed to run once per environment manually.
"""
import json
from pathlib import Path
from typing import Any

STORE_FILE = Path(".test_store.json")


class TestStore:
    def __init__(self, store_file: Path = STORE_FILE) -> None:
        self._file = store_file
        self._data: dict[str, Any] = self._load()

    def _load(self) -> dict:
        if self._file.exists():
            try:
                return json.loads(self._file.read_text(encoding="utf-8"))
            except Exception:
                return {}
        return {}

    def _persist(self) -> None:
        self._file.write_text(
            json.dumps(self._data, indent=2), encoding="utf-8"
        )

    def save(self, key: str, value: Any) -> None:
        """Save a value by key and immediately write to .test_store.json."""
        self._data[key] = value
        self._persist()

    def get(self, key: str) -> Any:
        """
        Return the stored value for key.
        Raises a clear error if the key is missing so the QA knows what to do.
        """
        if key not in self._data:
            available = list(self._data.keys()) or ["none"]
            raise KeyError(
                f"\n\n  Store key '{key}' not found."
                f"\n  → Run test_data scripts first for this environment"
                f"\n  → Keys currently in store: {available}\n"
            )
        return self._data[key]
