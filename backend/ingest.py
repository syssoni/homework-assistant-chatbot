import os

from dotenv import load_dotenv
from langchain_community.document_loaders import PyMuPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter 


from database import get_vectorstore


load_dotenv()
HF_TOKEN = os.getenv("HF_TOKEN")


if not os.getenv("HF_TOKEN"):
    raise ValueError("Please set huggingface api token environment variable")


DATA_PATH = "data"


def load_pdf(pdf_path: str):

    loader = PyMuPDFLoader(pdf_path)

    documents = loader.load()

    for doc in documents:
        
        doc.page_content = clean_text(doc.page_content)

        doc.metadata["source"] = os.path.basename(pdf_path)

        doc.metadata["page"] = doc.metadata.get("page", 0)

    return documents


def clean_text(text:str) -> str:

    lines = text.split("\n")

    cleaned = [line.strip() for line in lines if line.strip()]

    return " ".join(cleaned)



def chunk_documents(documents):

    splitter  = RecursiveCharacterTextSplitter(
        chunk_size=700,
        chunk_overlap=100,
        separators=["\n\n", "\n", ".", " ",""]
    )

    return splitter.split_documents(documents)



def generate_chunk_ids(chunks):

    ids = []

    chunk_counter = {}

    for chunk in chunks:

        source = chunk.metadata["source"]

        page = chunk.metadata["page"]

        key = (source, page)

        chunk_counter[key] = chunk_counter.get(key, 0)

        chunk_number = chunk_counter[key]

        chunk_id = f"{source}_page_{page}_chunk_{chunk_number}"

        ids.append(chunk_id)

        chunk_counter[key] += 1

    return ids



def add_documents(chunks):

    vectorstore = get_vectorstore()

    ids = generate_chunk_ids(chunks)

    vectorstore.add_documents(
        documents=chunks,
        ids = ids
    )

    print(f"Added {len(chunks)} chunks")



def ingest_document(pdf_path: str):

    filename = os.path.basename(pdf_path)

    delete_document(filename)

    print(f"\nProcessing {os.path.basename(pdf_path)}")

    documents = load_pdf(pdf_path)

    if not documents:
        print("No PDF files found")
        return 
    
    print(f"Loaded {len(documents)} pages")

    chunks = chunk_documents(documents)

    print(f"Created {len(chunks)} chunks")

    add_documents(chunks)

    print("Finished ingestion")



def delete_document(filename: str):

    vectorstore = get_vectorstore()

    collection = vectorstore.get()

    ids_to_delete = []

    for i, metadata in enumerate(collection["metadatas"]):

        if metadata.get("source") == filename:
            ids_to_delete.append(collection["ids"][i])

        if ids_to_delete:
            vectorstore.delete(ids=ids_to_delete)
            print(f"Deleted {len(ids_to_delete)} chunks")
        
        else:
            print("No chunks found. ")

    




    


