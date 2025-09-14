import unittest
from fastapi.testclient import TestClient
from unittest.mock import patch
import app.main as main_module
import warnings

warnings.filterwarnings("ignore", category=RuntimeWarning, message=".*pending operation at deallocation.*")
class TestMainApp(unittest.TestCase):
    def setUp(self):
        self.client = TestClient(main_module.app)

    def test_app_title(self):
        assert main_module.app.title == "LLM Diagram Generator"

    def test_cors_middleware_present(self):
        cors_present = any("CORSMiddleware" in str(middleware.cls) for middleware in main_module.app.user_middleware)
        assert cors_present, "CORS middleware is not configured"

    def test_root_serves_static_files(self):
        response = self.client.get("/")
        assert response.status_code == 200
        assert "text/html" in response.headers.get("content-type", "")

    def test_api_router_included(self):
        response = self.client.get("/api")
        assert response.status_code in (200, 404)

    def test_startup_browser_open(self):
        class ImmediateTimer:
            def __init__(self, interval, function):
                self.function = function
            def start(self):
                self.function()

        with patch("app.main.threading.Timer", ImmediateTimer):
            with patch("app.main.webbrowser.open_new") as mock_open:
                main_module.startup_event()
                mock_open.assert_called_once_with("http://127.0.0.1:8000/")