from transformers import pipeline
from langchain_community.llms import HuggingFacePipeline

# ✅ LOAD ONLY ONCE (GLOBAL)
pipe = pipeline(
    "text-generation",
    model="TinyLlama/TinyLlama-1.1B-Chat-v1.0",
    max_new_tokens=60,
    do_sample=False
)

llm = HuggingFacePipeline(pipeline=pipe)


def get_llm():
    return llm