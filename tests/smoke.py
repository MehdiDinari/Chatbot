# Mini test: construit un index sur 2 documents demo et pose une question simple.
import json, os, tempfile, pathlib
from app.ingest import ingest
from app.qa import answer_question

demo1 = """
La thermodynamique étudie les échanges d'énergie et la matière.
Un système fermé peut échanger de l'énergie mais pas de matière.
"""

demo2 = """
Thermodynamics studies energy exchanges. An isolated system exchanges neither energy nor matter.
"""

def write(path, txt):
    pathlib.Path(path).write_text(txt, encoding="utf-8")

def run():
    d = tempfile.mkdtemp()
    data1 = os.path.join(d, "fr.txt")
    data2 = os.path.join(d, "en.txt")
    write(data1, demo1)
    write(data2, demo2)
    idx = os.path.join(d, "idx.faiss")
    store = os.path.join(d, "store.json")
    ingest([data1, data2], idx, store, max_chunk_chars=200, chunk_overlap=20)
    res = answer_question(store, idx, "Quelle est la différence entre système fermé et isolé ?", k=4, use_rerank=False, provider="openai")
    print(json.dumps({k: (v if k != "contexts" else [c['meta'] for c in v]) for k, v in res.items()}, ensure_ascii=False, indent=2))

if __name__ == "__main__":
    run()
