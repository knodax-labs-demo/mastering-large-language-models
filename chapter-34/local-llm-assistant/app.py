import ollama
 
with open("knowledge_base.txt", "r") as file:
    knowledge = file.read()
 
print("Local LLM Assistant is ready.")
print("Type 'exit' to quit.\n")
 
while True:
 
    question = input("You: ")
 
    if question.lower() == "exit":
        break
 
    prompt = f"""
Use the following knowledge base to answer the question.
 
Knowledge Base:
{knowledge}
 
Question:
{question}
 
Answer:
"""
 
    response = ollama.chat(
        model="llama3",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )
 
    print(
        "\nAssistant:",
        response["message"]["content"]
    )
    print()
 

