from pathlib import Path
from fastapi import FastAPI, HTTPException, UploadFile
from pydantic import BaseModel, Field
from app.ingest import ingest
from app.rag import ask

app = FastAPI(title="AI Document Assistant")
DATA = Path("data")
DATA.mkdir(exist_ok=True)
MAX_BYTES = 10 * 1024 * 1024

class Question(BaseModel):
    question: str = Field(min_length=3, max_length=1000)

@app.get("/health")
def health():
    return {"status": "ok"}

@app.post("/upload")
def upload(file: UploadFile):
    name = Path(file.filename or "").name  # strips folder paths
    if Path(name).suffix.lower() not in {".pdf", ".txt", ".md"}:
        raise HTTPException(400, "Only PDF, TXT or MD files")
    content = file.file.read(MAX_BYTES + 1)
    if len(content) > MAX_BYTES:
        raise HTTPException(413, "File is larger than 10 MB")
    path = DATA / name
    path.write_bytes(content)
    try:
        count = ingest(path)
    except ValueError as e:
        raise HTTPException(400, str(e))
    return {"file": name, "chunks": count}

@app.post("/ask")
def ask_question(body: Question):
    return ask(body.question)