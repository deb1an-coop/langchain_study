from langchain_core.prompts import ChatPromptTemplate
from langchain_groq import ChatGroq
from pydantic import BaseModel, Field

from config import settings

llm = ChatGroq(
    model=settings.model_name,
    temperature=settings.temperature,
    api_key=settings.groq_api_key,
)

prompt = ChatPromptTemplate.from_messages(
    [
        ("system", "You are a {exp_level} research assitant. Be concise and factual"),
        ("human", "Research the following topic and give me 5 key points: {topic}"),
    ]
)

# topics = ["LangChain agents", "Temporal workflow orchestration", "RAG pipelines"]

# parser = StrOutputParser()

# chain = prompt | llm | parser

# result = chain.invoke(
#     {"exp_level": "Senior", "topic": "distributed systems in AI pipelines"}
# )
# # for topic in topics:
# #     print(f"\n{'=' * 50}")
# #     print(f"Topic: {topic}")
# #     print(f"\n{'=' * 50}")
# #     result = chain.invoke({"topic": topic})
# #     print(result)

# print(f"Senior: {result}")
# result = chain.invoke(
#     {"exp_level": "Junior", "topic": "distributed systems in AI pipelines"}
# )
# print(f"Junior: {result}")


class ResearchReport(BaseModel):
    summary: str = Field(description="One sentence summary")
    key_points: list[str] = Field(description="List of 5 key points")
    difficulty: str = Field(description="beginner, intermediate, or advanced")


structured_llm = llm.with_structured_output(ResearchReport)
# structured_prompt = ChatPromptTemplate.from_messages(
#     [
#         (
#             "system",
#             "You are a research assistant. Always respond in valid JSON only, no extra text.",
#         ),
#         (
#             "human",
#             """Research this topic: {topic}

#     Return a JSON object with exactly these keys:
#     - summary: one sentence summary
#     - key_points: list of 5 key points
#     - difficulty: one of 'beginner', 'intermediate', 'advanced'
#     """,
#         ),
#     ]
# )

# structured_chain = structured_prompt | llm | JsonOutputParser()

chain = prompt | structured_llm
result = chain.invoke(
    {"exp_level": "Senior", "topic": "Temporal workflow orchestration"}
)
# result = structured_llm.invoke("Temporal workflow orchestration")
# print(type(result))  # should be dict, not string
# print(result["summary"])
# print(result["difficulty"])
# for point in result["key_points"]:
#     print(f"  - {point}")
print(type(result))
if not isinstance(result, ResearchReport):
    raise TypeError(f"Expected Research Report, got {type(result)}")

print(result.summary)
print(result.key_points)
