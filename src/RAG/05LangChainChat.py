from langchain_community.chat_models.tongyi import ChatTongyi 
from langchain_core.messages import HumanMessage, AIMessage, SystemMessage

model = ChatTongyi(model="qwen3-max")

messages = [
    ("system", "你是Java后端开发工程师"),
    HumanMessage(content="Java 双亲委派是什么")
]

res = model.stream(messages)

for chunt in res :
    print(chunt.content, end="", flush=True)

