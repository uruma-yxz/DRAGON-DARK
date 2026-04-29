from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse, JSONResponse
from pydantic import ValidationError
from src.model.Api import Api
import json
import os

app = FastAPI()

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DB_PATH = os.path.join(BASE_DIR, "database", "cc.json")
HTML_PATH = os.path.join(BASE_DIR, "html", "index.html")

@app.get("/", response_class=HTMLResponse)
def home():
    if os.path.exists(HTML_PATH):
        with open(HTML_PATH, "r", encoding="utf-8") as f:
            return HTMLResponse(f.read())
    return HTMLResponse("<h1>Página inicial não encontrada.</h1>", status_code=404)

@app.get("/cc")
def cc():
    if not os.path.exists(DB_PATH):
        return JSONResponse(content=[])

    with open(DB_PATH, "r", encoding="utf-8") as dados:
        try:
            save = json.load(dados)
        except json.JSONDecodeError:
            save = []

    if isinstance(save, dict):
        save = [save] if save else []
    return JSONResponse(content=save)

@app.post("/sendCC")
async def sendCC(request: Request):
    try:
        payload = await request.json()
    except Exception:
        form = await request.form()
        payload = {
            "numero": form.get("numero"),
            "valid": form.get("valid"),
            "cvv": form.get("cvv"),
            "titular": form.get("titular"),
        }

    try:
        card = Api(**payload)
    except ValidationError as error:
        return JSONResponse(status_code=422, content={"detail": error.errors()})

    cards = []
    if os.path.exists(DB_PATH):
        with open(DB_PATH, "r", encoding="utf-8") as dados:
            try:
                cards = json.load(dados)
            except json.JSONDecodeError:
                cards = []

    if isinstance(cards, dict):
        cards = [cards] if cards else []

    cards.append(card.dict())
    with open(DB_PATH, "w", encoding="utf-8") as j:
        json.dump(cards, j, ensure_ascii=False, indent=2)

    return JSONResponse(content={"message": "Cartão salvo com sucesso."})