from langchain_core.prompts import ChatPromptTemplate
from dotenv import load_dotenv

chat_template = ChatPromptTemplate(
    [
        ("system", "You're an helpful {domain} expert"),
        ("human", "Explain in simple terms, what is {topic}"),
    ]
)

prompt = chat_template.invoke({"domain": "football", "topic": "Offside"})

print(prompt)
