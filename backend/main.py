from fastapi import FastAPI, UploadFile, File
import shutil
from services.ocr import extract_text_from_image
from services.rag import split_text, create_qa_chain
from services.embeddings import create_vector_store

app = FastAPI()

vectorstore = None
qa_chain = None

@app.post("/upload")
def upload_file(file: UploadFile = File(...)):
    global vectorstore, qa_chain

    file_path = f"data/{file.filename}"
    
    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    # OCR
    text = extract_text_from_image(file_path)

    # Split
    chunks = split_text(text)

    # Vector DB
    vectorstore = create_vector_store(chunks)

    # QA Chain
    qa_chain = create_qa_chain(vectorstore)

    return {"message": "Document processed successfully"}

@app.get("/ask")
def ask_question(query: str):
    global qa_chain
    if qa_chain:
        result = qa_chain.run(query)
        return {"answer": result}
    return {"error": "Upload document first"}