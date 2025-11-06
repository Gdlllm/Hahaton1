from fastapi import APIRouter, Form, Request
from fastapi.responses import HTMLResponse
from app.api.schemas import ComplaintIn

router = APIRouter()

# Принимаем как form-data из HTMX
@router.post("/complaints", response_class=HTMLResponse)
async def create_complaint_htmx(request: Request, text: str = Form(...)):
    # Черновой анализ-заглушка
    result = {
        "priority": "medium",
        "tuple": {"object":"route","time":"submitted_at","place":"белгісіз","aspect":"other"},
        "route": "№12",
        "advice_kk": "Маршрутқа қосымша автобус шығару ұсынылады."
    }
    # Возвращаем HTML-фрагмент для вставки в #result
    html = f"""
    <div class="card">
      <div><b>Басымдылық:</b> {result['priority']}</div>
      <div><b>Кортеж:</b> ({result['tuple']['object']} – {result['tuple']['time']} – {result['tuple']['place']} – {result['tuple']['aspect']})</div>
      <div><b>Маршрут:</b> {result['route']}</div>
      <div><b>Ұсыныс:</b> {result['advice_kk']}</div>
    </div>
    """
    return HTMLResponse(content=html)
