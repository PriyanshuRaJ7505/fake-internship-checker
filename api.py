from fastapi import FastAPI
from pydantic import BaseModel
from checker.scorer import check_message

app = FastAPI(title="Fake Internship Checker API")

class MessageIn(BaseModel):
    message: str

@app.get("/")
def home():
    return {"status": "ok", "app": "Fake Internship Checker"}

@app.post("/check")
def check(data: MessageIn):
    return check_message(data.message)
