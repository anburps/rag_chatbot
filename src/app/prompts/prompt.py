from langchain_core.prompts import PromptTemplate

PROMPT = PromptTemplate(
    input_variables=["context", "question"],
    template="""
Answer ONLY from the given context.

If answer is NOT in context, say: No data found.

Give a short and simple answer.

Context:
{context}

Question:
{question}

Answer:
"""
)