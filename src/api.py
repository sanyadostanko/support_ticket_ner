
from pathlib import Path

from fastapi import FastAPI
from fastapi.responses import FileResponse
from pydantic import BaseModel

from src.rubert_extractor import RuBERTExtractor


app = FastAPI(
    title="Извлечение продуктов и версий ПО",
    description="API для извлечения упоминаний продуктов и версий из тикетов поддержки",
    version="1.0.0"
)

extractor = RuBERTExtractor()

HTML_FILE = Path(__file__).resolve().parent.parent / "templates" / "index.html"


class TicketRequest(BaseModel):
    text: str


@app.get("/")
def home():
    return FileResponse(HTML_FILE)


@app.post("/extract")
def extract_entities(ticket: TicketRequest):
    result = extractor.extract(ticket.text)

    return {
        "text": ticket.text,
        "products": result["product"],
        "versions": result["version"]
    }
