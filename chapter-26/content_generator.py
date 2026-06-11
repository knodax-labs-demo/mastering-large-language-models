def generate_article(topic):
 
    return f"""
Article Title: {topic}
 
Introduction
{topic} is an important area of modern artificial intelligence.
 
Main Content
Large Language Models are transforming how organizations
build intelligent applications.
 
Conclusion
As AI continues to evolve, {topic} will become increasingly important.
"""
 
 
def summarize_text(text):
 
    words = text.split()
 
    return " ".join(words[:50]) + " ..."
 
 
def generate_email(subject):
 
    return f"""
Subject: {subject}
 
Dear Customer,
 
Thank you for your interest in our services.
 
We appreciate the opportunity to work with you.
 
Best Regards,
AI Assistant
"""
 
 
def generate_marketing_content(product):
 
    return f"""
Discover the power of {product}.
 
Boost productivity, improve efficiency,
and accelerate innovation with AI-powered solutions.
 
Learn more today.
"""
 
 
print("AI Content Generator")
 
print("1. Article")
print("2. Summary")
print("3. Email")
print("4. Marketing Content")
 
choice = input("Select option: ")
 
if choice == "1":
 
    topic = input("Enter topic: ")
 
    print(generate_article(topic))
 
elif choice == "2":
 
    text = input("Enter text: ")
 
    print(summarize_text(text))
 
elif choice == "3":
 
    subject = input("Enter email subject: ")
 
    print(generate_email(subject))
 
elif choice == "4":
 
    product = input("Enter product name: ")
 
    print(generate_marketing_content(product))
 
else:
 
    print("Invalid option")

