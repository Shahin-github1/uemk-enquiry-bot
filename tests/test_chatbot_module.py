import sys
from pathlib import Path

# Ensure backend is importable
ROOT_DIR = Path(__file__).resolve().parents[1]
BACKEND_DIR = ROOT_DIR / "backend"
sys.path.insert(0, str(BACKEND_DIR))

from backend.chatbot_module import chatbot


def test_chatbot_returns_response():
    """Basic smoke test to ensure chatbot() works."""
    query = "What are the admission requirements for UEM Kolkata?"
    response = chatbot(query)

    assert isinstance(response, str)
    assert response.strip() != ""
