from langchain_openai import ChatOpenAI, OpenAIEmbeddings
from pymongo import MongoClient
from langchain_mongodb import MongoDBAtlasVectorSearch

client = MongoClient("mongodb+srv://use you database set?appName=Cluster0")

api_key = "use any free API KEY"

db = client["LDRPRag"]
collection = db["textDoc"]
embeddings = OpenAIEmbeddings(api_key = api_key)
vector_store = MongoDBAtlasVectorSearch(
    collection = collection,
    embedding = embeddings,
    index_name = "LDRPRag_index"
)

query = "jack is in which jungale?"

ans = vector_store.similarity_search(query = query, k = 3)
print(ans)
context = " ".join(doc.page_content for doc in ans)

print("Context", context)

prompt = f"""answer based on following context only. is answer is not found in the context say you don't know.
Context: {context},
Question: {query}"""

llm = ChatOpenAI(model = "gpt-4o", api_key = api_key)
respons = llm.invoke(prompt)
print("Answer", respons.content)
