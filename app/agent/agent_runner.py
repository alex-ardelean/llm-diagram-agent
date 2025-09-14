import json
import re
from app.agent.prompt_engine import build_prompt
from app.tools.diagram_tool import generate_diagram_from_schema
from app.utils.llm import call_llm

async def handle_description(text: str) -> str:
    prompt = build_prompt(text, False)
    llm_response = call_llm(prompt)

    if not llm_response.strip():
        raise ValueError("LLM response was empty. Check your prompt or API setup.")

    try:
        clear_output = re.sub(r'^```(?:json)?\n?', '', llm_response)
        clear_output = re.sub(r'\n?```$', '', clear_output)

        schema = json.loads(clear_output)
    except json.JSONDecodeError as e:
        print("LLM output was not valid JSON:")
        print(llm_response)
        raise e

    image_path = generate_diagram_from_schema(schema)
    return image_path
