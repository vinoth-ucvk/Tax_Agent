from langsmith import Client
from dotenv import load_dotenv

load_dotenv()


client = Client()

for ds in client.list_datasets():
    print(ds.name)