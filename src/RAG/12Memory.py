from langchain_community.chat_models.tongyi import ChatTongyi
from langchain_core.prompts import PromptTemplate,ChatPromptTemplate,MessagesPlaceholder
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables.history import RunnableWithMessageHistory
from langchain_core.chat_history import InMemoryChatMessageHistory

model = ChatTongyi(model="qwen3-max")

prompt = PromptTemplate.from_template(
    "你需要根据会话历史 回应用户问题。对话历史：{chat_history},用户提问{input}，请回答"
)
chat_prompt = ChatPromptTemplate.from_messages([
    ("system", "你需要根据会话历史 回应用户问题。"),
    MessagesPlaceholder(variable_name="chat_history"),
    ("human", "请回答以下问题：{input}")
])

str_parser = StrOutputParser()

base_chain = prompt | model | str_parser

store = {} # key:session_id, value:InMemoryChatMessageHistory类对象 ，通过会话id获取InMemoryChatMessageHistory类对象
def get_history(session_id):
    if session_id not in store:
        store[session_id] = InMemoryChatMessageHistory()
    return store[session_id]

conversation_chain = RunnableWithMessageHistory(
    base_chain,     #被增强的原有chain
    get_history,      #通过会话id获取InMemoryChatMessageHistory类对象
    message_key="input",     #表示用户输入在模板中的占位符
    history_key="chat_history",        #表示用户输入在模板中的占位符
)

if __name__ == "__main__":
    session_config = {
        "configurable": {
            "session_id": "user_001"
        }
    }

    res = conversation_chain.invoke({"input": "小明有两只猫"},session_config)
    res = conversation_chain.invoke({"input": "小明有一只狗"}, session_config)
    res = conversation_chain.invoke({"input": "总共有几个宠物"}, session_config)
    print(res)