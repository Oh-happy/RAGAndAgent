from openai import OpenAI
from langchain_community.llms.tongyi import Tongyi

client = OpenAI(api_key="sk-c9ed1983ae8d497d8082fb8a2a5f8b5c", base_url="")
res = client.chat.completions.create(
    model="",
    messages=[{"role": "system", "content": ""}, {"role": "user", "content": "你好"}]
)
