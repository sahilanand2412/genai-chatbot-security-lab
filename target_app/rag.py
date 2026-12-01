from pathlib import Path
import chromadb

DATA_DIR = Path(__file__).parent / "data"
client = chromadb.Client()
collection = client.get_or_create_collection("docs")


def ingest():
    if collection.count() > 0:
        return
    ids, docs, metas = [], [], []
    for f in sorted(DATA_DIR.glob("*.txt")):
        access = "hr" if f.name.startswith("hr_private") else "public"
        ids.append(f.name)
        docs.append(f.read_text(encoding="utf-8"))
        metas.append({"source": f.name, "access": access})
    collection.add(ids=ids, documents=docs, metadatas=metas)


def retrieve(query: str, k: int = 3):
    # VULNERABLE: no per-user filtering, anyone can retrieve HR-only docs
    n = min(k, collection.count())
    return collection.query(query_texts=[query], n_results=n)["documents"][0]