# Démarrage 100% gratuit (local)

```bash
python -m venv .venv && source .venv/bin/activate
pip install --upgrade pip
pip install -r requirements.txt
# Ingestion (exemples)
python -m app.cli ingest --paths data/mon_livre.pdf --index models/bookbot.faiss --store models/store.json
# Question (local)
python -m app.cli ask --provider local "Donne la définition d'un système isolé"
# API (local)
uvicorn app.server:app --reload --port 8000
# POST /ask  { "question": "…", "provider": "local" }
```
