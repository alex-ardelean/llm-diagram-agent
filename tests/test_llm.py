import unittest
from unittest.mock import patch, MagicMock
from app.utils.llm import call_llm

class TestCallLLM(unittest.TestCase):
    def test_call_llm_success(self):
        mock_response = MagicMock()
        mock_response.text = "Hello from Gemini"

        with patch("app.utils.llm.GenerativeModel") as mock_model_class:
            mock_instance = mock_model_class.return_value
            mock_instance.generate_content.return_value = mock_response
            
            result = call_llm("Test prompt")
            self.assertEqual(result, "Hello from Gemini")
            mock_model_class.assert_called_once_with("gemini-2.0-flash")
            mock_instance.generate_content.assert_called_once()

    def test_call_llm_empty_prompt_raises(self):
        with self.assertRaises(ValueError):
            call_llm("   ")

    def test_call_llm_handles_exception(self):
        with patch("app.utils.llm.GenerativeModel") as mock_model_class:
            mock_instance = mock_model_class.return_value
            mock_instance.generate_content.side_effect = Exception("API error")
            
            result = call_llm("Test prompt")
            self.assertIsNone(result)
