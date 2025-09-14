import unittest
from unittest.mock import patch
import asyncio
from app.agent.agent_runner import handle_description

class TestHandleDescription(unittest.TestCase):
    def test_valid_llm_response(self):
        mock_prompt = "mock prompt"
        mock_llm_output = '{"entities": ["User", "Order"], "relations": []}'
        mock_image_path = "/tmp/diagram.png"

        with patch("app.agent.agent_runner.build_prompt", return_value=mock_prompt), \
             patch("app.agent.agent_runner.call_llm", return_value=mock_llm_output), \
             patch("app.agent.agent_runner.generate_diagram_from_schema", return_value=mock_image_path):
            result = asyncio.run(handle_description("user places an order"))
            self.assertEqual(result, mock_image_path)

    def test_empty_llm_response_raises(self):
        with patch("app.agent.agent_runner.build_prompt", return_value="mock"), \
             patch("app.agent.agent_runner.call_llm", return_value="   "):
            with self.assertRaises(ValueError) as context:
                asyncio.run(handle_description("empty response"))
            self.assertIn("LLM response was empty", str(context.exception))

    def test_invalid_json_from_llm_raises(self):
        invalid_json = "not { valid json }"
        with patch("app.agent.agent_runner.build_prompt", return_value="mock"), \
             patch("app.agent.agent_runner.call_llm", return_value=invalid_json):
            with self.assertRaises(Exception) as context:
                asyncio.run(handle_description("bad json"))
            self.assertTrue("Expecting value" in str(context.exception))

