import re
from app.utils.llm import call_llm
from app.agent.agent_runner import handle_description
from app.agent.prompt_engine import build_prompt

async def handle_chat(history: list[str], message: str) -> dict:
    context = "\n".join(history + [f"User: {message}"])

    prompt = build_prompt(context, True)
    llm_response = call_llm(prompt)
    clear_output = re.sub(r'^```(?:json)?\n?', '', llm_response)
    clear_output = re.sub(r'\n?```$', '', clear_output)
    print(clear_output)
    try:
        result = eval(clear_output)
    except Exception:
        result = {"action": "error", "message": "Could not parse assistant response."}

    if result.get("action") == "generate":
        path = await handle_description(result["description"])
        return {"action": "image", "image_path": path, "reset": True}
    return result