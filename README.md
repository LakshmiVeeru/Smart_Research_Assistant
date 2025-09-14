# Smart Research Assistant

**Smart Research Assistant** is an AI-powered research tool that allows users to ask questions and get precise answers based on the content of uploaded documents. It combines **Chroma DB** for document embedding and retrieval with **Google Gemini 2.5** for reasoning over the retrieved content.

---

## Features

- Upload `.pdf`, `.txt`, `.docx`, and `.pptx` files.
- Split documents into chunks for efficient vector storage.
- Store chunks with metadata (file name, page, chunk ID) in **Chroma DB**.
- Perform similarity search on documents to retrieve relevant chunks.
- Use **Google Gemini 2.5** LLM to generate answers based on the retrieved chunks.
- Async-ready pipeline for smooth integration with web apps or APIs.

---

## Installation

1. Clone the repository:

```bash
git clone https://github.com/YourUsername/Smart_Research_Assistant.git
cd Smart_Research_Assistant

Create and activate a virtual environment:

python -m venv .venv
source .venv/bin/activate   # Linux/Mac
.venv\Scripts\activate      # Windows


Install dependencies:

pip install -r requirements.txt


Create a .env file in the root folder with your API keys:

API_KEY=YOUR_GOOGLE_GENAI_API_KEY
LogLevel=INFO
systemprompt_file=system_prompt_location


Prompts

Stored in prompts.yml for easy management.

Supports multiple prompt types:

expert_prompt – for Q&A using document context.

summary_prompt – for summarizing documents (optional).


Requirements

Python 3.10+

google-genai

pyyaml

python-dotenv

chromadb (or your vector database)

Document loaders:

PyPDFLoader

TextLoader

Docx2txtLoader

UnstructuredPowerPointLoader

