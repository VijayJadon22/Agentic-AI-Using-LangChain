from langchain_anthropic import ChatAnthropic
from dotenv import load_dotenv

load_dotenv()

model = ChatAnthropic(model_name="claude-fable-5-2")

result = model.invoke("What is the capital of India?")
print(result.content)
