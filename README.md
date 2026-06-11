# Mastering Large Language Models
### From Foundations to Production AI Applications

Source code repository for the book **Mastering Large Language Models: From Foundations to Production AI Applications** by **SK Singh**.

This repository contains hands-on examples, projects, and reference implementations that accompany the book. The code is organized by chapter and includes practical demonstrations covering Large Language Models (LLMs), Prompt Engineering, Retrieval-Augmented Generation (RAG), Vector Databases, Fine-Tuning concepts, Local LLMs, and Production AI applications.

---

## Repository Structure

```text
mastering-large-language-models/
├── chapter-11/
├── chapter-18/
├── chapter-24/
├── chapter-25/
├── chapter-26/
├── chapter-32/
│   └── ai-chatbot/
├── chapter-33/
│   └── enterprise-knowledge-assistant/
├── chapter-34/
│   └── local-llm-assistant/
├── LICENSE
└── README.md
```

---

## Topics Covered

The examples in this repository demonstrate concepts including:

- Large Language Models (LLMs)
- Prompt Engineering
- OpenAI API Integration
- Hugging Face Models
- Embeddings
- Vector Databases
- ChromaDB
- Retrieval-Augmented Generation (RAG)
- AI Chatbots
- Enterprise Knowledge Assistants
- Local LLM Applications
- Ollama
- AI Application Deployment
- Production Architecture Patterns

---

## Prerequisites

Before running the examples, ensure the following software is installed:

- Python 3.10 or later
- pip
- Git

Optional:

- Ollama (for local LLM projects)
- OpenAI API Key (for cloud-based examples)

---

## Setting Up a Python Virtual Environment

It is recommended to create an isolated Python environment before installing dependencies.

### macOS / Linux

Create a virtual environment:

```bash
python3 -m venv .venv
```

Activate the environment:

```bash
source .venv/bin/activate
```

Verify activation:

```bash
which python
```

You should see a path inside the `.venv` directory.

Upgrade pip:

```bash
pip install --upgrade pip
```

Install project dependencies:

```bash
pip install -r requirements.txt
```

---

## Running the Examples

Navigate to a chapter directory:

```bash
cd chapter-32/ai-chatbot
```

Run the example:

```bash
python app.py
```

---

## Using Local LLMs with Ollama

Several projects in this repository support local LLM execution using Ollama.

Install and start Ollama:

```bash
ollama serve
```

Download a model:

```bash
ollama pull llama3
```

Run the model:

```bash
ollama run llama3
```

The Local LLM Assistant project demonstrates how to integrate Python applications with locally hosted models.

---

## Capstone Projects

### AI Chatbot
Build a complete AI-powered chatbot application using modern LLM APIs.

### Enterprise Knowledge Assistant
Implement a Retrieval-Augmented Generation (RAG) system that answers questions using enterprise documents.

### Local LLM Assistant
Build a private AI assistant powered by Ollama and local language models.

---

## Book Information

**Mastering Large Language Models: From Foundations to Production AI Applications**

Learn:

- AI and Generative AI Fundamentals
- Transformer Architecture
- Prompt Engineering
- Embeddings and Vector Databases
- Retrieval-Augmented Generation (RAG)
- Fine-Tuning Concepts
- Local LLM Deployment
- AI Application Development
- Production Architecture Patterns

---

## License

This repository is licensed under the MIT License. See the LICENSE file for details.

---
