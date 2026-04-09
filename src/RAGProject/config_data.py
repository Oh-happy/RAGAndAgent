from openai.types import embedding

md5_path = "./md5.txt"

# Chroma
collection_name = "rag"
persist_directory = "./chroma_db"

chunk_size = 500.
chunk_overlap = 50
separators =["\n\n","\n",".","!","?","。","！","？"," ",""]


similarity_threshold = 2  # 检索返回匹配的文档数量

embedding_model_name = "text-embedding-v4"
chat_model_name = "qwen3-max"

max_split_char_number = 1000

session_config = {
    "configurable": {
        "session_id": "user_001",
    }
}