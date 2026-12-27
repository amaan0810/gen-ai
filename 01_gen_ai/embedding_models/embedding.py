from langchain_google_genai import GoogleGenerativeAIEmbeddings
from dotenv import load_dotenv

load_dotenv()

embeddings = GoogleGenerativeAIEmbeddings(
    model="gemini-embedding-2",
    output_dimensionality=64
    )

vector=embeddings.embed_query("Hello my name is amaan")

print(vector)
print(len(vector))

