import os
from langchain_community.document_loaders import TextLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_openai import OpenAIEmbeddings
from pymongo import MongoClient

api_key = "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"

# 1. Resolve example.txt relative to this script's folder (day4)
file_path = os.path.join(os.path.dirname(__file__), "example1.txt")
loader = TextLoader(file_path, encoding="utf-8")
documents = loader.load()

text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=500,
    chunk_overlap=100
)

docs = text_splitter.split_documents(documents)

# 2. Pass the api_key directly to OpenAIEmbeddings
embeddings = OpenAIEmbeddings(api_key=api_key)

client = MongoClient("mongodb+srv://krishoffwork2707_db_user:krish1234@cluster0.kt2eejh.mongodb.net/?appName=Cluster0")

db = client["LDRPRag"]
collection = db["textDoc"]

for doc in docs:
    embedding = embeddings.embed_query(doc.page_content)
    document_data = {
        "text": doc.page_content,
        "embedding": embedding
    }
    collection.insert_one(document_data)

print("Documents ingested and stored in MongoDB.")
