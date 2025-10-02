from typing import List, Dict, Optional
from .config import settings

def generate_openai(system_prompt: str, user_prompt: str) -> str:
    import os, httpx, json
    api_key = settings.openai_api_key
    if not api_key:
        raise RuntimeError("OPENAI_API_KEY manquant pour l'adaptateur OpenAI.")
    model = settings.openai_model
    url = "https://api.openai.com/v1/chat/completions"
    headers = {"Authorization": f"Bearer {api_key}", "Content-Type": "application/json"}
    payload = {
        "model": model,
        "messages": [
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_prompt},
        ],
        "temperature": 0.2
    }
    with httpx.Client(timeout=60.0) as client:
        r = client.post(url, headers=headers, json=payload)
        r.raise_for_status()
        data = r.json()
    return data["choices"][0]["message"]["content"]

def generate_local(system_prompt: str, user_prompt: str, model_name: str = "Qwen/Qwen2.5-1.5B-Instruct") -> str:
    # Local, 100% gratuit : petit modèle instruct open-source (CPU/GPU).
    # Remarque: pour de meilleures perfs, utiliser un GPU ou un modèle quantifié.
    from transformers import AutoTokenizer, AutoModelForCausalLM, pipeline
    tok = AutoTokenizer.from_pretrained(model_name)
    mdl = AutoModelForCausalLM.from_pretrained(model_name, device_map="auto")
    pipe = pipeline("text-generation", model=mdl, tokenizer=tok, max_new_tokens=384, do_sample=False)
    # Format chat léger
    prompt = f"<<SYS>>\n{system_prompt}\n<</SYS>>\n[USER]: {user_prompt}\n[ASSISTANT]:"
    out = pipe(prompt)[0]["generated_text"]
    # extraire après le marqueur
    if "[ASSISTANT]:" in out:
        out = out.split("[ASSISTANT]:", 1)[-1].strip()
    return out.strip()

def generate_answer(contexts: List[Dict], question: str, lang: str = "auto", provider: str = "local") -> str:
    # Construit un prompt "grounded" avec citations
    def fmt_ctx(c):
        meta = c.get("meta", {})
        src = meta.get("source", "?")
        loc = meta.get("loc", "")
        return f"— Source: {src} {loc}\n{c['text']}"
    joined = "\n\n".join(fmt_ctx(c) for c in contexts)
    system = (
        "Tu es un assistant RAG. Réponds UNIQUEMENT avec les informations des extraits fournis. "
        "Si la réponse n'est pas dans le contexte, dis que tu ne sais pas. "
        "Cite systématiquement les sources en fin de phrases importantes."
    )
    if provider == "openai":
        return generate_openai(system, f"QUESTION ({lang}): {question}\n\nCONTEXTE:\n{joined}")
    else:
        return generate_local(system, f"QUESTION ({lang}): {question}\n\nCONTEXTE:\n{joined}")
