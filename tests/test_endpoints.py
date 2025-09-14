import unittest
from fastapi.testclient import TestClient
from unittest.mock import patch, AsyncMock
import tempfile
from pathlib import Path
from app.main import app

class TestApiEndpoints(unittest.TestCase):
    def setUp(self):
        self.client = TestClient(app)

    @patch("app.api.endpoints.handle_description", new_callable=AsyncMock)
    def test_generate_diagram(self, mock_handle_description):
        with tempfile.TemporaryDirectory() as tmpdir:
            fake_file = Path(tmpdir) / "image.png"
            fake_file.write_bytes(b"\x89PNG\r\n\x1a\n")

            mock_handle_description.return_value = str(fake_file)

            response = self.client.post("/generate", json={"description": "A simple diagram"})
            self.assertEqual(response.status_code, 200)
            self.assertIn("image/png", response.headers.get("content-type", ""))

            mock_handle_description.assert_awaited_once_with("A simple diagram")

    @patch("app.api.endpoints.handle_chat")
    def test_assistant_chat(self, mock_handle_chat):
        mock_handle_chat.return_value = {"action": "ask", "question": "What database?"}

        response = self.client.post(
            "/assistant",
            json={"history": ["Hello"], "message": "I want a diagram"}
        )
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json(), {"action": "ask", "question": "What database?"})

        mock_handle_chat.assert_called_once_with(["Hello"], "I want a diagram")
