import os
os.environ["GOOGLE_API_KEY"]="AIzaSyD7TM-h8iukt9oBCOWzOTdpmh7OllY9Zts"
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_google_genai import GoogleGenerativeAIEmbeddings,ChatGoogleGenerativeAI
from langchain_community.vectorstores import FAISS




loader = PyPDFLoader("C:/Users/261065/Downloads/shameer_resume.pdf")
docs = loader.load()
splitter = RecursiveCharacterTextSplitter(chunk_size=500,chunk_overlap = 100)
split_docs=splitter.split_documents(docs)
embeddings = GoogleGenerativeAIEmbeddings(model = "gemini-embedding-001")
vectorstore = FAISS.from_documents(split_docs,embeddings)
retriver = vectorstore.as_retriever(search_kwargs={"k":5})
llm = ChatGoogleGenerativeAI(model = "gemini-flash-lite-latest",temperature = 0)
query = "what is his total years of experience ?"
docs = retriver.invoke(query)

context="\n".join([doc.page_content for doc in docs ])
prompt = f""" 
answer using context below 
do not add extra information 
be concise(1-2 sentences)
context:{context}
question:{query}
"""

response= llm.invoke(prompt)
print(response.content)