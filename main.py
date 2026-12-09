from langchain_ollama import ChatOllama
from langchain_core.prompts import ChatPromptTemplate

from langchain_core.output_parsers import StrOutputParser

llm = ChatOllama(
    model="qwen3:1.7b",
    base_url="http://localhost:11434",
    temperature=0,
)

prompt = ChatPromptTemplate.from_messages([
    ("system", "You are a senior backend engineer."),
    (
        "human",
        "Explain {topic} for a {level} backend developer. "
        "Use {language} language."
    )
])

chain = prompt | llm | StrOutputParser()

response = chain.invoke({
    "topic": "Redis",
    "level": "Beginner",
    "language": "English",
})
print(type(response))
print(isinstance(response, str))
