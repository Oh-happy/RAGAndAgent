from langchain_community.embeddings import DashScopeEmbeddings

model = DashScopeEmbeddings()


print(model.embed_query("我是JAVA开发工程师"))
print(model.embed_documents(["JAVA", "PYTHON"]))