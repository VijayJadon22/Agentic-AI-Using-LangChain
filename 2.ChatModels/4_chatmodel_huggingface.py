from langchain_huggingface import ChatHuggingFace, HuggingFaceEndpoint
from dotenv import load_dotenv

load_dotenv()

llm = HuggingFaceEndpoint(repo_id="zai-org/GLM-5.3")

model = ChatHuggingFace(llm=llm)

result = model.invoke("Hey who are you?")
print(result)
