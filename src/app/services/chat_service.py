from langchain_core.runnables import RunnablePassthrough
from langchain_core.output_parsers import StrOutputParser

from app.llm.gemini import get_llm
from app.retriever.retriever import get_retriever
from app.prompts.prompt import PROMPT


def get_chain():
    retriever = get_retriever()
    llm = get_llm()

    def format_docs(docs):
        return "\n\n".join(doc.page_content for doc in docs)

    chain = (
        {"context": retriever | format_docs, "question": RunnablePassthrough()}
        | PROMPT
        | llm
        | StrOutputParser()
    )

    return chain


def ask(query):
    chain = get_chain()
    result = chain.invoke(query)

    # clean output
    if "Answer:" in result:
        result = result.split("Answer:")[-1].strip()

    # ❗ STRICT CHECK (IMPORTANT)
    if result == "" or "i don't know" in result.lower():
        return "No data found"

    return result