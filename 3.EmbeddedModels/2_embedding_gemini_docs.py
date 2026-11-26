from langchain_google_genai import GoogleGenerativeAIEmbeddings
from dotenv import load_dotenv

load_dotenv()

embeddings = GoogleGenerativeAIEmbeddings(model="gemini-embedding-001")

documents = ["Delhi is the capital of India", "Dhaka is the capital of Bangladesh"]

vector = embeddings.embed_documents(documents)

print(vector)
print("Vector dimensions:", len(vector))
