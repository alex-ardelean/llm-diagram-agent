from fastapi import FastAPI
from app.api.endpoints import router as api_router
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
import webbrowser
import threading

app = FastAPI(title="LLM Diagram Generator")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(api_router)
app.mount("/", StaticFiles(directory="app/interface", html=True), name="")

@app.on_event("startup")
def startup_event():
    def open_browser():
        url = "http://127.0.0.1:8000/"
        webbrowser.open_new(url)

    threading.Timer(1.5, open_browser).start()
