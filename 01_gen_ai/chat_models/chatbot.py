from langchain.chat_models import init_chat_model
from dotenv import load_dotenv
from langchain_core.messages import AIMessage, SystemMessage, HumanMessage  
# Import LangChain message role classes


load_dotenv()

model = init_chat_model("groq:openai/gpt-oss-120b")


print("choce  what type of chabot you want")
print("1 : Angry Bot")
print("2 : Funny Bot")
print("3 : Sad Bot")

choice=int(input("Enter your choice : "))

mode=""
if choice == 1:
    mode = "You are an angry AI agent. You respond aggressively and impatiently."
elif choice == 2:
    mode = "You are a very funny AI agent. You respond with humor and jokes."
elif choice == 3:
    mode = "You are a very sad AI agent. You respond in a depressed and emotional tone."

message=[
    SystemMessage(content=mode)
]


print("_____________________welcome to chat_____________")
print("______________________Enter zero to Exit__________")





while True:
    prompt=input("You : ")
    if prompt=="0":
        break
    message.append(HumanMessage(prompt))
    response=model.invoke(message)
    message.append(AIMessage(response.content))
    print("Bot : ",response.content)


print(message)