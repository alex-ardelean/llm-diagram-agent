import unittest
from unittest.mock import patch, AsyncMock
import asyncio
from app.agent.assistant_agent_runner import handle_chat

class TestHandleChat(unittest.TestCase):
    def test_regular_response(self):
        mock_response = "{'action': 'reply', 'message': 'Hello there!'}"

        with patch("app.agent.assistant_agent_runner.build_prompt", return_value="mock prompt"), \
             patch("app.agent.assistant_agent_runner.call_llm", return_value=mock_response):
            result = asyncio.run(handle_chat(["Hello"], "Hi"))
            self.assertEqual(result["action"], "reply")
            self.assertEqual(result["message"], "Hello there!")

    def test_generate_action_triggers_diagram(self):
        mock_response = "{'action': 'generate', 'description': 'A user registers'}"
        mock_path = "/path/to/image.png"

        with patch("app.agent.assistant_agent_runner.build_prompt", return_value="mock prompt"), \
             patch("app.agent.assistant_agent_runner.call_llm", return_value=mock_response), \
             patch("app.agent.assistant_agent_runner.handle_description", new_callable=AsyncMock, return_value=mock_path):
            result = asyncio.run(handle_chat([], "Draw a diagram"))
            self.assertEqual(result["action"], "image")
            self.assertEqual(result["image_path"], mock_path)
            self.assertTrue(result["reset"])

    def test_invalid_llm_output(self):
        invalid_response = "this is not a valid python dict"

        with patch("app.agent.assistant_agent_runner.build_prompt", return_value="mock prompt"), \
             patch("app.agent.assistant_agent_runner.call_llm", return_value=invalid_response):
            result = asyncio.run(handle_chat([], "bad output"))
            self.assertEqual(result["action"], "error")
            self.assertIn("Could not parse", result["message"])
