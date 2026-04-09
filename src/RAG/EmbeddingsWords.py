from openai import OpenAI
from dotenv import load_dotrnv
load_dotrnv()
import os

client = OpenAI()
def get_embeddings(texts, model="text-embedding-3-large"):
  data = client.embeddings.create(input=texts, model=model).data
  return  [x.embedding for x in data]
test_query = ["大模型"]
vector= get_embeddings(test_query)
print(vector)
print(vector[0])
print(len(vector[0]))
