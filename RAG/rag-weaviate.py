import os
import warnings
import requests

os.environ["GOOGLE_API_KEY"]="AIzaSyD7TM-h8iukt9oBCOWzOTdpmh7OllY9Zts"

# Some environments cannot verify this cloud endpoint's issuer chain correctly.
# Force requests to skip certificate verification for this script only.
orig_request = requests.Session.request

def insecure_request(self, method, url, **kwargs):
    kwargs.setdefault("verify", False)
    return orig_request(self, method, url, **kwargs)

requests.Session.request = insecure_request
warnings.filterwarnings("ignore", message="Unverified HTTPS request")

import weaviate
from langchain_community.vectorstores import Weaviate as LC_Weaviate
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters  import RecursiveCharacterTextSplitter
from langchain_google_genai import GoogleGenerativeAIEmbeddings,ChatGoogleGenerativeAI

client_secret = weaviate.AuthApiKey("RnkrSk5YVkMxOEU3YWM0WV9hZk5xTEJMMk1Kb1lwU3ZXM2FxSU5tanZIcUNLNS9nc2V5OSs4RklGUmVZPV92MjAw")
client = weaviate.Client(
    url="https://ccq8oqarqsuyokwdixvqra.c0.asia-southeast1.gcp.weaviate.cloud",
    auth_client_secret=client_secret,
    startup_period=None,
)

loader = PyPDFLoader("C:/Users/261065/Downloads/shameer_resume.pdf")
docs= loader.load()
splitter=RecursiveCharacterTextSplitter(chunk_size=500,chunk_overlap=100)
split_docs = splitter.split_documents(docs)
embeddings = GoogleGenerativeAIEmbeddings(model = "gemini-embedding-001")
vectorstore = LC_Weaviate.from_documents(split_docs,embeddings,client)
retriver = vectorstore.as_retriever(search_kwargs={"k":5})
llm= ChatGoogleGenerativeAI(model="gemini-flash-lite-latest",temperature =0)
query="what is his total years of experience ?"
docs = retriver.invoke(query)
context="\n".join([doc.page_content for doc in docs])
prompt = f"""
answer using context below 
do not add extra information 
be concise(1-2 sentences)
context:{context}
question:{query}
"""
response=llm.invoke(prompt)
print(response.content)

