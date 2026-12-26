from langchain_openai import OpenAIEmbeddings
from dotenv import load_dotenv

load_dotenv()

embedding = OpenAIEmbeddings(model="text-embedding-3-large", dimensions=32)

documents = ["Delhi is the capital of India",
             "Kolkata is the capital of Wast Bengal"
             ]

result = embedding.embed_query("Delhi is the capital of India")

print(result)
