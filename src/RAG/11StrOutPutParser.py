import sympy
from langchain_community.chat_models.tongyi import ChatTongyi
from langchain_core.prompts import PromptTemplate,MessagesPlaceholder
from langchain_core.runnables import RunnableLambda

from langchain_core.output_parsers import StrOutputParser,JsonOutputParser

parser = StrOutputParser()
json_parser = JsonOutputParser()
model = ChatTongyi(model="qwen3-max")



prompt = PromptTemplate.from_template(
    "我邻居姓：{lastname}，刚生了{gender}，请起名，仅告知名字无需其他内容"
)

chain = prompt | model | parser |model
res = chain.invoke(input={"lastname": "张", "gender": "女儿"})
print(res.content)

#-------------------------------------------------------------------------------------------------------------

first_prompt = PromptTemplate.from_template(
    "我邻居姓：{lastname}，刚生了{gender}，请起名"
    "并封装为JSON格式返回给我。要求和key是name，value就是你起的名字，请严格遵循格式要求。"
)

second_prompt = PromptTemplate.from_template(
    "姓名{name}，请帮我解析含义。"
)

chain = first_prompt | model | json_parser | second_prompt |model
res = chain.invoke(input={"lastname": "张", "gender": "女儿"})
print(res.content)

#-------------------------------------------------------------------------------------------------------------

my_func = RunnableLambda(lambda x: {"name": x.content})

first_prompt = PromptTemplate.from_template(
    "我邻居姓：{lastname}，刚生了{gender}，请起名，仅告知名字无需其他内容"
)

second_prompt = PromptTemplate.from_template(
    "姓名{name}，请帮我解析含义。"
)

chain = first_prompt | model | my_func | second_prompt |model
res = chain.invoke(input={"lastname": "张", "gender": "女儿"})
print(res.content)