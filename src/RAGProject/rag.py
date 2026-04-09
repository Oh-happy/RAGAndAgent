from langchain_core.documents import Document
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnablePassthrough, RunnableWithMessageHistory, RunnableLambda

import config_data as config
from langchain_core.prompts import PromptTemplate, ChatPromptTemplate, MessagesPlaceholder

from file_history_store import get_history
from vector_stores import VectorStoreService
from langchain_community.embeddings import DashScopeEmbeddings
from langchain_community.chat_models.tongyi import ChatTongyi

class RagService(object):
    def __init__(self):
        self.vector_store_service = VectorStoreService(
            embedding=DashScopeEmbeddings(model=config.embedding_model_name)
        )
        self.prompt_template = ChatPromptTemplate.from_messages(
            [
                ("system", "你是一个知识问答助手，以我提供的已知参考资料为主，简洁和专业的回答用户问题，参考资料：{context}。"),
                ("system", "用户对话历史记录如下。"),
                MessagesPlaceholder(variable_name="history"),
                ("human", "请回答以下问题：{input}"),
            ]
        )

        self.chat_model = ChatTongyi(model=config.chat_model_name)

        self.chain = self.__get_chain()


        self.embedding_model = DashScopeEmbeddings()

    def __get_chain(self):
        retriever = self.vector_store_service.get_retriever()

        def format_document(docs :list[ Document]):
            if not docs:
                return  "无相关参考资料"
            formatted_str = ""
            for d in docs:
                formatted_str += f"文档片段：{d.page_content}\n文档原始数据：{d.metadata}\n\n"
            return formatted_str

        def format_for_retriever(value: dict) -> str:

            return value["input"]

        def format_for_prompt_template(value):
            # {input, context, history}
            new_value = {}
            new_value["input"] = value["input"]["input"]
            new_value["context"] = value["context"]
            new_value["history"] = value["input"]["history"]
            return new_value

        chain = (
            {
                "input":RunnablePassthrough(),
                "context": RunnableLambda(format_for_retriever) | retriever | format_document
            } | RunnableLambda(format_for_prompt_template) | self.prompt_template | self.chat_model | StrOutputParser ()
        )

        conversation_chain = RunnableWithMessageHistory(
            chain,
            get_history,
            message_key="input",
            history_messages_key="history"
        )

        return conversation_chain