import os, json, httpx

SYSTEM_PROMPT = (
    "Ты — LLM-агент для анализа жалоб на общественный транспорт Астаны.\n"
    "Задачи: 1) детект языка kk|ru|mixed; 2) приоритет low|medium|high|critical;\n"
    "3) извлечение кортежа (object,time,place,aspect из словаря);\n"
    "4) короткая рекомендация на казахском.\n"
    "Ответ ТОЛЬКО в виде одного JSON по заданной схеме. Если данных нет — ставь null.\n"
    "Не выходи за словарь приоритетов и аспектов.\n"
    'Схема: {"language":"kk|ru|mixed","priority":"low|medium|high|critical",'
    '"tuple":{"object": "string|null","time":"YYYY-MM-DDThh:mm:ssZ|string|null","place":"string|null",'
    '"aspect":"punctuality|crowding|safety|staff_behavior|vehicle_condition|payment|other"},'
    '"recommendation_kk":"string"}'
)

USER_TMPL = (
    "Входные данные для анализа жалобы. Верни ответ строго по JSON-схеме.\n\n"
    "received_at: {received_at}\n"
    "text: \"\"\"{text}\"\"\"\n"
)

def analyze(received_at: str, text: str) -> dict:
    payload = {
        "model": os.getenv("OLLAMA_MODEL", "qwen2.5:1.5b-instruct-q4_K_M"),
        "prompt": f"<|system|>\n{SYSTEM_PROMPT}\n<|user|>\n" + USER_TMPL.format(received_at=received_at, text=text),
        "options": {"temperature": 0.2},
        "format": "json"
    }
    with httpx.Client(timeout=180) as client:
        r = client.post("http://127.0.0.1:11434/api/generate", json=payload)
        r.raise_for_status()
        content = r.json()["response"]
        return json.loads(content)
