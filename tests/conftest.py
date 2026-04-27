from __future__ import annotations

import pytest

from app import main


@pytest.fixture(autouse=True)
def _reset_users_state():
    main.reset_users_state()
    yield
    main.reset_users_state()

