import os, json
from llama_cpp import Llama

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

_llm_instance = None

def get_llm():
    global _llm_instance
    if _llm_instance is None:
        model_path = os.getenv("LLAMA_MODEL")
        _llm_instance = Llama(
            model_path=model_path,
            n_ctx=4096,
            n_gpu_layers=0,
            verbose=False,
        )
    return _llm_instance

def analyze(received_at: str, text: str) -> dict:
    prompt = f"<|system|>\n{SYSTEM_PROMPT}\n<|user|>\n" + USER_TMPL.format(received_at=received_at, text=text)
    out = get_llm()(
        prompt=prompt,
        temperature=0.2,
        max_tokens=512,
        stop=["</s>"]
    )
    content = out["choices"][0]["text"].strip()
    # try strict JSON parse
    try:
        return json.loads(content)
    except json.JSONDecodeError:
        start, end = content.find("{"), content.rfind("}")
        if start >= 0 and end >= 0:
            return json.loads(content[start:end+1])
        raise
