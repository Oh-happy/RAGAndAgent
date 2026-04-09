from langchain_core.vectorstores import InMemoryVectorStore
from langchain_community.embeddings import DashScopeEmbeddings
from langchain_community.document_loaders import CSVLoader
from langchain_chroma import Chroma

vector_store = InMemoryVectorStore(embedding=DashScopeEmbeddings())

loader = CSVLoader(file_path="./data/csv.csv", encoding="utf-8", source_column="source")

documents = loader.load()

vector_store.add_documents(
    documents=documents,
    ids=["id"+str(i) for i in range(len(documents))],
    metadatas=[doc.metadata for doc in documents],
)

vector_store.delete(["id1", "id2"])

result = vector_store.similarity_search(
    "张三",
    k=2    #  检索的结构要几个
)

#----------------------------------------------------------------------------
#chroma向量数据库

vector_store = Chroma(
    collection_name="chroma_collection",
    embedding_function=DashScopeEmbeddings(),
    persist_directory="./chroma_db"
)

result = vector_store.similarity_search(
    "张三",
    k=2,    #  检索的结构要几个
    filter={"source": "csv.csv"}
)