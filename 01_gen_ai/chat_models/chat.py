from langchain.chat_models import init_chat_model
from langchain_google_genai import ChatGoogleGenerativeAI

from dotenv import load_dotenv


load_dotenv()


# model = init_chat_model("google_genai:gemini-3.8-flash")
# model = init_chat_model("groq:openai/gpt-oss-120b")

model = ChatGoogleGenerativeAI(model="gemini-3.5-flash-lite")


# print(model)

# response = model.invoke("Explain LangChain in one sentence.")
# print(response.text)

for chunk in model.stream("give me a paragraph about machine learning"):
    print(chunk.text, end="", flush=True)
print()