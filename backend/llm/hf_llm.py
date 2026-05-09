from langchain_community.llms import HuggingFaceHub
import os

def get_hf_llm():
    return HuggingFaceHub(
        repo_id=os.getenv("MODEL_NAME"),
        huggingfacehub_api_token=os.getenv("HF_TOKEN")
    )