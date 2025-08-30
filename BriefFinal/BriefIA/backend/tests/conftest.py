# backend/tests/conftest.py
import asyncio
import sys
import os
import pytest
import httpx  # <-- important
# backend/tests/conftest.py
import asyncio, sys, os, pytest, httpx
# ... (le reste inchangé)

@pytest.fixture(scope="session")
def anyio_backend():
    # Force anyio à n'utiliser que asyncio
    return "asyncio"

@pytest.fixture
async def client():
    transport = httpx.ASGITransport(app=app)
    async with httpx.AsyncClient(transport=transport, base_url="http://test") as ac:
        yield ac


# S'assurer que "backend" est importable quand on lance pytest depuis la racine
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)

from backend.app.main import app  # noqa: E402

# Fix event loop policy on Windows for pytest-async
if sys.platform.startswith("win"):
    asyncio.set_event_loop_policy(asyncio.WindowsSelectorEventLoopPolicy())  # type: ignore[attr-defined]

@pytest.fixture
async def client():
    # Nouveau: on utilise un transport ASGI dédié
    transport = httpx.ASGITransport(app=app)
    async with httpx.AsyncClient(transport=transport, base_url="http://test") as ac:
        yield ac
