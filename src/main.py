import os
from dotenv import load_dotenv

from langchain_openai import ChatOpenAI

load_dotenv()

llm = ChatOpenAI(
    model="nvidia/nemotron-3.5-super-vl-120b-a12b",
    base_url="https://integrate.api.nvidia.com/v1",
    api_key=os.environ["NVIDIA_API_KEY"],
    temperature=0.2,
    max_tokens=1024
)

response = llm.invoke(
    "Explain artificial intelligence in simple words."
)

print(response.content)