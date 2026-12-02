
from fastapi import FastAPI
from dotenv import load_dotenv

from routers.students import router as student_router
from routers.chat import router as chat_router


load_dotenv()

app = FastAPI(
    title="Day 5 Student and ChatBot API",
    description="FastAPI Introduction and Routing Project",
    version="1.0.0"
)


app.include_router(student_router)
app.include_router(chat_router)


@app.get("/")
def home():
    return {
        "message": "Hello World! Welcome to FastAPI"
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy"
    }
