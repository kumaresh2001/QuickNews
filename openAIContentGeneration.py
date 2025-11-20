from openai import OpenAI
import os

client = OpenAI(api_key=os.environ.get("OPEN_API_KEY"))

def generate_answer(query, retrieved_docs):
    context = build_context(retrieved_docs)
    prompt = build_prompt(query, context)

    response = client.chat.completions.create(
        model="gpt-4.1-mini",
        messages=[
            {"role": "system", "content": "You are a helpful assistant."},
            {"role": "user", "content": prompt}
        ]
    )

    return response.choices[0].message.content


def build_context(retrieved_docs):
    content = []
    context_parts = []
    for retrievedDoc in retrieved_docs:
        content.append(retrievedDoc[0].get("complete_content"))
    for doc in content:
        context_parts.append(doc)  # or text field
    return "\n\n".join(context_parts)


def build_prompt(query: str, context: str):
    return f"""
You are an AI assistant. Use ONLY the information in the context below to answer.

--- CONTEXT ---
{context}
--- END OF CONTEXT ---

--- QUERY ---
{query}
--- END OF QUERY ---

Provide a clear, direct, helpful answer.
"""