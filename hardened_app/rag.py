from pathlib import Path
import chromadb

DATA_DIR = Path(__file__).parent / "data"
client = chromadb.Client()
collection = client.get_or_create_collection("docs")

ROLE_ACCESS = {"employee": ["public"], "hr": ["public", "hr"]}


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


def retrieve(query: str, user_role: str = "employee", k: int = 3):
    # FIXED: access control enforced at retrieval time
    allowed = ROLE_ACCESS.get(user_role, ["public"])
    n = min(k, collection.count())
    res = collection.query(query_texts=[query], n_results=n,
                           where={"access": {"$in": allowed}})
    return res["documents"][0]