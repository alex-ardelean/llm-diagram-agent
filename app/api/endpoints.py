from fastapi import APIRouter
from pydantic import BaseModel
from fastapi.responses import FileResponse
from fastapi.responses import JSONResponse
from app.agent.agent_runner import handle_description
from app.agent.assistant_agent_runner import handle_chat

router = APIRouter()

class DiagramRequest(BaseModel):
    description: str

class ChatRequest(BaseModel):
    history: list[str]
    message: str

@router.post("/generate")
async def generate_diagram(request: DiagramRequest):
    file_path = await handle_description(request.description)
    return FileResponse(file_path, media_type="image/png")

@router.post("/assistant")
async def assistant_chat(request: ChatRequest):
    response = await handle_chat(request.history, request.message)
    return JSONResponse(content=response)