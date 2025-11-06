# Astana Transport Complaints — LLM + Dashboard

Роль 2 и 3 в одном сервисе: анализ жалоб локальной LLM и визуализация агрегатов.

## Быстрый старт (Windows + VS Code + PostgreSQL)
1. Клонируй папку проекта. Скопируй `.env.example` в `.env` и правь при необходимости.
2. Установи зависимости:
   ```bash
   python -m venv .venv
   .venv\Scripts\activate
   pip install -r requirements.txt
   ```
3. Создай таблицы автоматически:
   ```bash
   uvicorn app.main:app --reload
   ```
   Первый запуск создаст таблицы в БД.
4. Настрой LLM:
   - **llama.cpp**: скачай GGUF Qwen2.5 1.5B Instruct Q4 в `models\` и пропиши `LLM_BACKEND=llama`, `LLAMA_MODEL=...`.
   - **Ollama**: `OLLAMA_MODEL=qwen2.5:1.5b-instruct-q4_K_M`, `LLM_BACKEND=ollama`, запусти `ollama serve`.
5. Прогони демо-данные (в другом терминале):
   ```bash
   python scripts/seed_demo.py
   ```
6. Открой дашборд: http://127.0.0.1:8000/dashboard

## API
### POST /api/complaint
```json
{
  "received_at": "2025-11-04T06:00:00Z",
  "text": "Маршрут 12 ..."
}
```
Ответ: JSON со строгой схемой из LLM и записью в БД.

### GET /api/agg
Возвращает агрегаты для:
- Самых проблемных маршрутов
- Распределения по приоритетам
- Частоты аспектов

## Примечания
- Если модель выдаёт невалидный JSON, парсер пытается вырезать корректный блок.
- Для скорости можно поставить `temperature=0.0`.
- Дашборд — на Chart.js по CDN.
