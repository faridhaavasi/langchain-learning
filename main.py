from pydantic import BaseModel, Field

from langchain_ollama import ChatOllama
from langchain_core.prompts import ChatPromptTemplate


# 1. Define output schema
class ProductAnalysis(BaseModel):
    product_name: str = Field(description="Product name")
    price: int = Field(ge=0, description="Price in Toman")
    is_available: bool
    category: str


# 2. Initialize LLM
llm = ChatOllama(
    model="qwen3:1.7b",
    base_url="http://localhost:11434",
    temperature=0,
)


# 3. Define prompt
prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        "You are a product analysis assistant. "
        "Extract product information and return structured data."
    ),
    (
        "human",
        "Analyze this product:\n{product_data}"
    ),
])


# 4. Enable structured output
structured_llm = llm.with_structured_output(
    ProductAnalysis,
    method="json_schema",
)


# 5. Build chain
chain = prompt | structured_llm


# 6. Invoke
result = chain.invoke({
    "product_data": """
    Product: Lenovo ThinkPad
    Price: 45000000 Toman
    Availability: In stock
    Category: Laptop
    """
})


print(type(result))
print(result)
print(result.model_dump())
