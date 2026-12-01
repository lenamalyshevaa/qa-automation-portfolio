import sqlite3
from pathlib import Path

import pytest


@pytest.fixture
def db():
    conn = sqlite3.connect(":memory:")
    conn.execute("PRAGMA foreign_keys = ON")
    schema = Path(__file__).parent / "schema.sql"
    conn.executescript(schema.read_text())
    yield conn
    conn.close()