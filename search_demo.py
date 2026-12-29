import chromadb
from google import genai
from pypdf import PdfReader

client = genai.Client()

chroma_client = chromadb.PersistentClient(path="./health_db")
collection = chroma_client.get_or_create_collection(
    name="health_docs",
    metadata={"hnsw:space": "cosine"},
)


def read_pdf(path):
    if path.endswith(".txt"):
        with open(path, encoding="utf-8") as f:
            return f.read()
    reader = PdfReader(path)
    return "\n".join(page.extract_text() or "" for page in reader.pages)


def chunk_text(text, size=800, overlap=100):
    chunks = []
    start = 0
    while start < len(text):
        chunks.append(text[start : start + size])
        start += size - overlap
    return chunks


def index_file(path="health.txt"):
    text = read_pdf(path)
    chunks = chunk_text(text)
    ids = [f"{path}_{i}" for i in range(len(chunks))]
    metadatas = [{"source": path, "chunk": i} for i in range(len(chunks))]

    collection.upsert(ids=ids, documents=chunks, metadatas=metadatas)
    print(f"Indexed {len(chunks)} chunks from {path}")


def search(question, k=2, max_distance=0.75):
    results = collection.query(
        query_texts=[question],
        n_results=k,
        include=["documents", "distances"],
    )

    hits = []
    for doc, dist in zip(results["documents"][0], results["distances"][0]):
        if dist <= max_distance:
            hits.append((doc, dist))
    return hits


if __name__ == "__main__":
    index_file("health.txt")
    print(search("How much sleep do adults need?", max_distance=2))