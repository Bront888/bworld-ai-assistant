import os
from openai import OpenAI
from app.data import PRODUCTS

client = OpenAI(api_keys=os.getenv("OPENAI_API_KEY"))

def retrieve(query: str, top_k: int = 3):
    query = query.lower
    scored = []
    for p in PRODUCTS:
        text = f"{p['name']} {p['category']} {p['description']}".lower()
        score = sum(1 for word in query.split() if word in text)
        if score > 0:
            scored.append((score, p))
    scored.sort(key=lambda x: x[0], reverse=True)
    return [p for _, p in scored[:top_k]]

def answer_question(question: str) -> dict:
    docs = retrieve(question)
    if not docs:
        return {"answer": "I don't have that in the Bworld catalogue. We have bedding, curtains, towels and decor. What are you looking for?", "sources": []}
    context = "\n".join([f"- {p['name']} ({p['category']}) - {p['price']}: {p['description']}" for p in docs])

    prompt = f"""You are Bworld Interiors assistant. Answer ONLY from the cataglogue below. If not in catalogue say you don't have it. Never invent prices.
    
Catalogue:
{context}

Customer question: {question}
Answer in a helpful short way and mention prices."""
    res = client.chat.completions.create(
        model='gpt-4o-mini',
        messages=[{"role": "user", "content": prompt}],
        temperature=0.2,
    )
    return {"answer": res.choices[0].message.content, "sources": docs}