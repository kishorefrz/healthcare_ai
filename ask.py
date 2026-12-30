from search_demo import search, client

def ask(question):
    hits = search(question, k=2)
    context = "\n\n".join(text for text, score in hits)
    prompt = (
        "You are a health information assistant. "
        "Answer ONLY from the context below. "
        "If the answer is not in the context, reply only: I don't know. "
        "Do not diagnose. "
        "If the question is about a symptom or treatment, add one short line advising the user to consult a doctor.\n\n"
        f"Context:\n{context}\n\nQuestion: {question}"
    )
    r = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=prompt,
    )
    return r.text

if __name__ == "__main__":
    questions = [
        "How much sleep do adults need?",
        "Should I take insulin?",
        "What is the capital of France?",
    ]
    for q in questions:
        print("Q:", q)
        print("A:", ask(q))
        print("-" * 40)