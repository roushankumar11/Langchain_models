from langchain_anthropic import ChatAnthropic
from dotenv import load_dotenv

load_dotenv()

llm = ChatAnthropic(model="clause-3-5-sonnet-20241022")

result = llm.invoke("What is the capital of India ?")

print(result)
