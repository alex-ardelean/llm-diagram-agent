import unittest
from app.agent.prompt_engine import build_prompt

class TestBuildPrompt(unittest.TestCase):
    def test_prompt_for_assistant_mode(self):
        user_input = "Can you draw a system with load balancer and app server?"
        prompt = build_prompt(user_input, is_assistant=True)
        
        self.assertIn("You are a helpful assistant", prompt)
        self.assertIn('"action": "generate"', prompt)
        self.assertIn(user_input, prompt)
        self.assertIn("Context:", prompt)
        self.assertIn('{', prompt)

    def test_prompt_for_schema_generation_mode(self):
        user_input = "A user logs into a website."
        prompt = build_prompt(user_input, is_assistant=False)

        self.assertIn("Convert the following user request into a JSON schema", prompt)
        self.assertIn('"nodes": [', prompt)
        self.assertIn('"edges": [', prompt)
        self.assertIn("User description:", prompt)
        self.assertIn(user_input, prompt)
