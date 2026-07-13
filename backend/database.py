from langchain_chroma import Chroma
from langchain_huggingface import HuggingFaceEmbeddings


embeddings  = None


embedding_model = "BAAI/bge-base-en-v1.5"
CHROMA_PATH = "./chroma_db"

    
def build_embeddings():
    global embeddings

    if embeddings is None:
        embeddings  = HuggingFaceEmbeddings(model_name = embedding_model)

    return embeddings


def get_vectorstore():
    return Chroma(
        persist_directory=CHROMA_PATH,
        embedding_function=build_embeddings()
    )


def build_retriever(vectorstore):
    retriever = vectorstore.as_retriever(
        search_type = "mmr",
        search_kwargs={
            "k":8,
            "fetch_k":20,
            "lambda_mult":0.5
        }
    )
    return retriever


def get_retriever():

    vectorstore = get_vectorstore()

    return vectorstore.as_retriever(
        search_type="mmr",
        search_kwargs={
            "k": 8,
            "fetch_k": 20,
            "lambda_mult": 0.5
        }
    )






