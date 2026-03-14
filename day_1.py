from langchain_core.messages import HumanMessage, SystemMessage
from langchain_groq import ChatGroq

from config import settings

llm = ChatGroq(
    model=settings.model_name,
    temperature=settings.temperature,
    api_key=settings.groq_api_key,
)

messages = [
    SystemMessage(content="You are helpful assistant."),
    HumanMessage(content="Explain what a LangChain agent is in 3 bullet points."),
]

response = llm.invoke(messages)
print(response.content)
