# BookBot FR/EN — RAG Chatbot pour livres (Python)

Chatbot **multilingue (français/anglais)** adapté aux livres (PDF/EPUB/texte) basé sur **RAG** (Retrieval‑Augmented Generation).
- Ingestion de livres → nettoyage → découpage (chunks) → embeddings multilingues → index FAISS.
- Requêtes en FR/EN → recherche sémantique → rerank → génération de réponse **avec citations**.
- API FastAPI et CLI.

## Pile technique
- **Embeddings** : `sentence-transformers/distiluse-base-multilingual-cased-v2` (rapide, multilingue).
- **Index** : `faiss-cpu` (recherche vectorielle).
- **Rerank (optionnel)** : `cross-encoder/ms-marco-MiniLM-L-6-v2`.
- **LLM** : adaptateur OpenAI (par défaut) ou Transformers local (falcon/llama2/…).
- **Parsing** : PDF avec `pymupdf` (fitz), EPUB avec `ebooklib`.
- **Langue** : `langdetect` auto.
- **Serveur** : FastAPI.

## Installation rapide
```bash
python -m venv .venv && source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install --upgrade pip
pip install -r requirements.txt
# (Optionnel) Installez Tesseract pour OCR d'images dans PDF si nécessaire.
```

Configurez la clé si vous utilisez OpenAI :
```bash
export OPENAI_API_KEY="sk-..."   # Windows PowerShell: $env:OPENAI_API_KEY="sk-..."
```

## Utilisation
### 1) Ingestion & indexation
```bash
python -m app.cli ingest --paths data/mon_livre.pdf data/autre.epub --index models/bookbot.faiss --store models/store.json
```
Vous pouvez placer vos fichiers dans `data/` puis passer leur chemin.

### 2) Poser des questions (CLI)
```bash
python -m app.cli ask --index models/bookbot.faiss --store models/store.json "Explique le chapitre sur les équilibres acide-base."
```

### 3) Lancer l'API
```bash
uvicorn app.server:app --reload --port 8000
```
Endpoints principaux :
- `POST /ingest` : { paths: [ ... ] }
- `POST /ask` : { question: "...", k: 6, use_rerank: true }
- `GET /health`

## Bonnes pratiques de découpage (chunking)
- Taille ~700–1200 caractères avec chevauchement 10–15%.
- Normaliser espaces, enlever sommaires répétitifs, conserver titres comme **métadonnées**.

## Évaluation (rapide)
- `tests/smoke.py` contient une vérification simple sur un mini corpus.
- Pour une évaluation sérieuse, préparez un fichier Q/A de référence et calculez `Recall@k`, `MRR`, et une **note d’attribution** (citations pertinentes).

## Remarques
- Si vous n’avez pas d’API LLM, l’adaptateur Transformers local peut générer, mais nécessite un modèle et plus de ressources GPU/CPU.
- Le RAG garantit que les réponses s’appuient sur le **contenu des livres**. Le bot cite ses sources (fichier + pages approximatives lorsque disponibles).


## Mode 100% gratuit (local)
Par défaut, le projet utilise **un modèle open‑source local** via `transformers` (aucune clé API nécessaire).
- Modèle par défaut : `Qwen/Qwen2.5-1.5B-Instruct` (Apache-2.0, léger et gratuit).
- Vous pouvez en choisir un autre (ex : `mistralai/Mistral-7B-Instruct-v0.2`) selon votre matériel.

### Poser une question (local)
```bash
python -m app.cli ask --provider local "Résume le chapitre 2."
```

### Lancer l'API (local)
```bash
uvicorn app.server:app --reload --port 8000
# POST /ask { "question": "…", "provider": "local" }
```
