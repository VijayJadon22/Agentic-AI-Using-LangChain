from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import PromptTemplate
from dotenv import load_dotenv

load_dotenv()

model = ChatGoogleGenerativeAI(model="gemini-3.5-flash-lite")

while True:
    user_input = input("You:")
    if user_input == "exit":
        break
    result = model.invoke(user_input)
    print(f"AI: {result.content[0]['text']}")
