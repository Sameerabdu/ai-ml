import os
os.environ["GOOGLE_API_KEY"]="AIzaSyD7TM-h8iukt9oBCOWzOTdpmh7OllY9Zts"
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_google_genai import GoogleGenerativeAIEmbeddings,ChatGoogleGenerativeAI
from langchain_community.vectorstores import Pinecone as LC_Pinecone
from pinecone import Pinecone

pc=Pinecone(api_key="pcsk_4M5Jso_4DbeK2amrDCbCRzreaBkkXdDw2tuZ9KDLXA7UKj937ony2wiJBQbUMGXGYRkWvE")
index = pc.Index("rag-index")

loader = PyPDFLoader("C:/Users/261065/Downloads/shameer_resume.pdf")
docs= loader.load()
splitter=RecursiveCharacterTextSplitter(chunk_size=500,chunk_overlap=100)
split_docs = splitter.split_documents(docs)
embeddings = GoogleGenerativeAIEmbeddings(model = "gemini-embedding-001")
vectorstore = LC_Pinecone.from_documents(split_docs,embeddings,index_name="rag-index")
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

# import certifi
# import os

# os.environ['SSL_CERT_FILE'] = certifi.where()

# from pinecone import Pinecone

# import httpx
# client = httpx.Client(verify=False)
# print(httpx.get("https://api.pinecone.io").status_code)

# pc = Pinecone(api_key="pcsk_4M5Jso_4DbeK2amrDCbCRzreaBkkXdDw2tuZ9KDLXA7UKj937ony2wiJBQbUMGXGYRkWvE")
# print(pc.list_indexes())