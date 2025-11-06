from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse, PlainTextResponse
from fastapi.staticfiles import StaticFiles
from starlette.templating import Jinja2Templates
from pathlib import Path
from app.api.routes_public import router as public_router

# Инициализация приложения
app = FastAPI(title="Transport Agent API")

# Пути к шаблонам и статике
BASE_DIR = Path(__file__).resolve().parent
templates = Jinja2Templates(directory=str(BASE_DIR / "templates"))
app.mount("/static", StaticFiles(directory=str(BASE_DIR / "static")), name="static")

# Подключаем API
app.include_router(public_router, prefix="/api", tags=["public"])

# Проверка
@app.get("/health", response_class=PlainTextResponse)
def health():
    return "ok"

# Страницы
@app.get("/", response_class=HTMLResponse)
def form_page(request: Request):
    return templates.TemplateResponse("complaint_form.html", {"request": request, "title": "Форма шағымы"})

@app.get("/list", response_class=HTMLResponse)
def list_page(request: Request):
    return templates.TemplateResponse("list.html", {"request": request, "title": "Список шағымдар"})

@app.get("/dashboard", response_class=HTMLResponse)
def dashboard_page(request: Request):
    return templates.TemplateResponse("dashboard.html", {"request": request, "title": "Дашборд"})
