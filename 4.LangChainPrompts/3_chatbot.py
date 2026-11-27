from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import PromptTemplate
from langchain_core.messages import HumanMessage, AIMessage, SystemMessage
from dotenv import load_dotenv

load_dotenv()

model = ChatGoogleGenerativeAI(model="gemini-3.5-flash-lite")

chat_history = [SystemMessage(content="You're an helpful AI assistant")]

while True:
    user_input = input("You:")
    if user_input.lower() == "exit":
        break
    if user_input.strip() == "":
        continue
    chat_history.append(HumanMessage(content=user_input))
    result = model.invoke(chat_history)
    chat_history.append(AIMessage(content=result.content[0]["text"]))
    print(f"AI: {result.content[0]['text']}")

print(chat_history)
