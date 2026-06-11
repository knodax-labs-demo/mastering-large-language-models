from pypdf import PdfReader
from sklearn.feature_extraction.text import TfidfVectorizer
import chromadb
 
# Step 1: Load PDF
reader = PdfReader("aws-security-guide.pdf")
 
text = ""
for page in reader.pages:
    page_text = page.extract_text()
    if page_text:
        text += page_text + "\n"
 
print("PDF text extracted successfully.")
 
# Step 2: Create text chunks
chunk_size = 500
chunks = [
    text[i:i + chunk_size]
    for i in range(0, len(text), chunk_size)
]
 
print("Chunks Created:", len(chunks))
 
# Step 3: Generate embeddings
vectorizer = TfidfVectorizer()
embeddings = vectorizer.fit_transform(chunks).toarray()
 
print("Embedding Shape:", embeddings.shape)
 
# Step 4: Store embeddings in ChromaDB
client = chromadb.PersistentClient(path="./knowledge_db")
 
collection = client.get_or_create_collection(
    name="knowledge_assistant"
)
 
# Optional: clear old records if rerunning
existing = collection.get()
if existing["ids"]:
    collection.delete(ids=existing["ids"])
 
for i, chunk in enumerate(chunks):
    collection.add(
        ids=[f"chunk_{i}"],
        documents=[chunk],
        embeddings=[embeddings[i].tolist()]
    )
 
print("Knowledge base created successfully.")
 
# Step 5: Ask a question
query = "How can I secure my AWS account?"
 
query_embedding = vectorizer.transform([query]).toarray()[0]
 
results = collection.query(
    query_embeddings=[query_embedding.tolist()],
    n_results=3
)
 
# Step 6: Build retrieved context
retrieved_context = "\n\n".join(results["documents"][0])
 
print("\nRetrieved Context:")
print(retrieved_context)
 
# Step 7: Create final prompt
prompt = f"""
Use the following context to answer the question.
 
Context:
{retrieved_context}
 
Question:
{query}
 
Answer:
"""
 
print("\nFinal Prompt Sent to LLM:")
print(prompt)
 
# Step 8: Simulated answer
sample_answer = """
To secure your AWS account, enable multi-factor authentication (MFA),
use IAM roles instead of long-term access keys, follow least-privilege
permissions, encrypt sensitive data at rest and in transit, and monitor
activity using AWS CloudTrail, Amazon CloudWatch, and AWS Config.

"""
 
print("\nKnowledge Assistant Response:")
print(sample_answer)

