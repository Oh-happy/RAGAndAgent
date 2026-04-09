from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.document_loaders import TextLoader,PyPDFLoader

loader = TextLoader("./data/text.txt", encoding="utf-8")

loader = PyPDFLoader(
    file_path="./data/pdf.pdf",
    mode = "single",  # 默认是page模式，每个页面形成一个Document文档对象，  single模式，不管有多少也，只返回一个Document对象
    password="123456"
)

docs = loader.load()

RecursiveCharacterTextSplitter(
    chunk_size=1000,  #分段最大字符数
    chunk_overlap=0,   #分段之间允许重叠字符数
    length_function=len,
    separators=["\n\n", "\n", " ", ""]
).split_documents(docs)
