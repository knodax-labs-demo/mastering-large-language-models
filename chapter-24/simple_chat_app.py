import uuid
from datetime import datetime
 
chat_sessions = {}
 
def create_session():
    session_id = str(uuid.uuid4())
    chat_sessions[session_id] = []
    return session_id
 
def add_message(session_id, role, message):
    chat_sessions[session_id].append({
        "role": role,
        "message": message,
        "timestamp": datetime.now().isoformat()
    })
 
def get_chat_history(session_id):
    return chat_sessions.get(session_id, [])
 
def build_context(session_id):
    history = get_chat_history(session_id)
    context = ""
 
    for item in history:
        context += f"{item['role'].capitalize()}: {item['message']}\n"
 
    return context
 
def generate_response(user_message, context):
    # Simulated LLM response for beginner-friendly demo
    if "rag" in user_message.lower():
        return "RAG stands for Retrieval-Augmented Generation. It improves LLM responses by retrieving relevant external knowledge before generating an answer."
    elif "fine-tuning" in user_message.lower():
        return "Fine-tuning adapts a pre-trained LLM to a specific task, domain, or response style using additional training data."
    else:
        return "I understand your question. In a real application, this message would be sent to an LLM API along with the conversation context."
 
def chat():
    session_id = create_session()
    print("Simple LLM Chat Application")
    print(f"Session ID: {session_id}")
    print("Type 'exit' to end the chat.\n")
 
    while True:
        user_message = input("User: ")
 
        if user_message.lower() == "exit":
            print("Chat ended.")
            break
 
        add_message(session_id, "user", user_message)
 
        context = build_context(session_id)
        assistant_response = generate_response(user_message, context)
 
        add_message(session_id, "assistant", assistant_response)
 
        print(f"Assistant: {assistant_response}\n")
 
if __name__ == "__main__":
    chat()

