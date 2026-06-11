import os
import chromadb
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

api_key = os.getenv("OPENAI_API_KEY")

if not api_key:
    raise ValueError("OPENAI_API_KEY is not set.")

client = OpenAI(api_key=api_key)

chroma_client = chromadb.Client()

collection = chroma_client.create_collection(
    name="enterprise_docs"
)

def get_embedding(text):
    response = client.embeddings.create(
        model="text-embedding-3-small",
        input=text
    )

    return response.data[0].embedding

def load_document(file_path):
    with open(file_path, "r", encoding="utf-8") as file:
        return file.read()

def split_text(text, chunk_size=300):
    return [
        text[i:i + chunk_size]
        for i in range(0, len(text), chunk_size)
    ]

def index_documents():
    document_text = load_document(
        "documents/employee_handbook.txt"
    )

    chunks = split_text(document_text)

    embeddings = [
        get_embedding(chunk)
        for chunk in chunks
    ]

    collection.add(
        ids=[str(i) for i in range(len(chunks))],
        documents=chunks,
        embeddings=embeddings
    )

    print("Documents indexed successfully.")

def retrieve_documents(question, top_k=2):
    query_embedding = get_embedding(question)

    results = collection.query(
        query_embeddings=[query_embedding],
        n_results=top_k
    )

    return results["documents"][0]

def generate_answer(question, context):
    prompt = f"""
You are an enterprise knowledge assistant.

Use only the following context to answer the question.

Context:
{context}

Question:
{question}

Answer:
"""

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    return response.choices[0].message.content

def ask_assistant(question):
    retrieved_docs = retrieve_documents(question)

    context = "\n".join(retrieved_docs)

    answer = generate_answer(question, context)

    return answer

if __name__ == "__main__":
    index_documents()

    print("Enterprise Knowledge Assistant is ready.")
    print("Type 'exit' to quit.\n")

    while True:
        question = input("You: ")

        if question.lower() == "exit":
            print("Goodbye!")
            break

        answer = ask_assistant(question)

        print("\nAssistant:", answer)
        print()
