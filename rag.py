from pypdf import PdfReader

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
        chunks.append(text[start:start + size])
        start += size - overlap
    return chunks

if __name__ == "__main__":
    text = read_pdf("health.txt")
    chunks = chunk_text(text)
    print(len(text), "characters,", len(chunks), "chunks")
    print(chunks[0])