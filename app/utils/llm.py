from vertexai.generative_models import GenerativeModel
from vertexai import init
import os
from dotenv import load_dotenv

load_dotenv()

PROJECT_ID = os.getenv("PROJECT_ID")
LOCATION = os.getenv("LOCATION")

init(project=PROJECT_ID, location=LOCATION)

def call_llm(prompt: str,
             model_name: str = "gemini-2.0-flash",
             temperature: float = 0.2,
             max_tokens: int = 1024,
             top_p: float = 0.8,
             top_k: int = 40) -> str:
    """
    Call Gemini chat model with a prompt and return the response text.
    
    Args:
        prompt: The input prompt
        model_name: Supported options:
                   - "gemini-2.0-flash"
        temperature: Lower for more deterministic responses
        max_tokens: Maximum length of the response
        top_p: Nucleus sampling parameter
        top_k: Top-k sampling parameter
    
    Returns:
        The generated text response
    """
    
    if not prompt.strip():
        raise ValueError("Prompt must not be empty.")

    try:
        model = GenerativeModel(model_name)
        response = model.generate_content(
            prompt,
            generation_config={
                "temperature": temperature,
                "max_output_tokens": max_tokens,
                "top_p": top_p,
                "top_k": top_k,
            }
        )
        return response.text
    
    except Exception as e:
        print(f"Error calling Gemini model: {str(e)}")
        return None
