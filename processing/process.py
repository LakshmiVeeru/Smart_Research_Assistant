import pytesseract
from PIL import Image
from pdf2image import convert_from_bytes
from docx2pdf import convert as docx2pdf
import tempfile
import os
from io import BytesIO
from fastapi import UploadFile
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain_community.document_loaders import TextLoader , PyPDFLoader,Docx2txtLoader,UnstructuredPowerPointLoader
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_chroma.vectorstores import Chroma
from uuid import uuid4
from transformers import pipeline, AutoModelForSeq2SeqLM

#embedding model
embeddings = HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")
# Persist DB location
PERSIST_DIR = "./chroma_db"
vectorstore = Chroma(
        embedding_function=embeddings,
        persist_directory=PERSIST_DIR,
        collection_name="Search_Documents",create_collection_if_not_exists=True
    )

def ocr_image(image: Image.Image) -> str:
    """Run OCR on a single image"""
    return pytesseract.image_to_string(image)

def process_pdf_with_ocr(file_content: bytes) -> str:
    """Extract text from PDF using OCR"""
    images = convert_from_bytes(file_content)  # convert PDF pages to images
    text = ""
    for img in images:
        text += ocr_image(img) + "\n"
    return text

def process_image_file(file_content: bytes) -> str:
    """Extract text from JPG/PNG using OCR"""
    img = Image.open(BytesIO(file_content))
    return pytesseract.image_to_string(img)

def process_file(file_path,extension,file):

    if extension=='.txt':
        loader = TextLoader(file_path,encoding="utf-8")
    elif extension=='.pdf':
        loader = PyPDFLoader(file_path=file_path)
    elif extension=='.docx':
        loader = Docx2txtLoader(file_path=file_path)
    elif extension=='.pptx':
        loader = UnstructuredPowerPointLoader(file_path=file_path)
    

    document = loader.load()
    splitter = RecursiveCharacterTextSplitter(chunk_size=500,chunk_overlap=50)
    chunks = splitter.split_documents(document)

    # Bulk add source metadata
    for i, d in enumerate(chunks):
        unique_id = str(uuid4())
        d.metadata.update({"source": file.filename, "chunk_id": unique_id,"page": d.metadata.get('page_label','')})

    
    vectorstore.add_documents(chunks)
    # Chroma.add_documents(chunks)
    # Persist the vector store to disk
    # vectorstore.persist()
    print(f"Documents successfully added to the persistent vector store in '{PERSIST_DIR}'")
    return "Document(s) successfully added"


def query_response(query:str):

    filter_by_file = {"source": "my_document.pdf"}

# Create a retriever that applies the filter to every search for multi documents
    # retriever = vectorstore.as_retriever(
    #     search_kwargs={
    #         'filter': filter_by_file,
    #         'k': 5
    #     }
    # )

    docs=vectorstore.similarity_search(query=query,k=5) #Top 3 matches
    response = []
    
    if not docs:
        return {"answer": "No relevant documents found.", "sources": []}
    
    context =  "\n\n".join([d.page_content for d in docs])

    # for doc in docs:
    #     response.append(
    #        {"Content":doc.page_content,
    #         "metadata":doc.metadata}
    #     )

    llm = pipeline("text2text-generation", model="google/flan-t5-large")

    prompt = f"""Answer the question based only on the context below. 
If the context does not contain enough information, say so.

Context:
{context}

Question: {query}
Answer:"""
    
    response = llm(prompt, max_length=300, do_sample=False)
    print(response)
    source = [ {"Filename":d.metadata.get('source',''), "page":d.metadata.get('page_label','')} for d in docs]

    return {
        "query" : query,
        "response" : response,
        "source" : source
    }

