import faiss
import numpy as np
import google.generativeai as genai
from PyPDF2 import PdfReader
from fastapi import FastAPI,UploadFile,File,Form


app = FastAPI()

genai.configure(api_key="AIzaSyD7TM-h8iukt9oBCOWzOTdpmh7OllY9Zts")
model = genai.GenerativeModel("gemini-flash-lite-latest")


def read_pdf(path):
    reader = PdfReader(path)
    text =""
    for page in reader.pages:
        content=page.extract_text()
        if content:
            text+= content+"\n"
    return text

pdf = read_pdf("C:/Users/261065/Downloads/shameer_resume.pdf")

def split_text(data, chunk_size=100,overlap=50):
    words = data.split()
    chunks = []
    for i in range(0,len(words),chunk_size-overlap):
        chunk = "".join(words[i:i+chunk_size])
        chunks.append(chunk)
    return chunks


document = split_text(pdf)

def embed(text):
    result = genai.embed_content(
        model ="gemini-embedding-001",
        content = text
    )

    return np.array(result["embedding"],dtype="float32")



def save_to_vectordb(dbfiles):
    
    doc_vectors = np.array([ embed(docs) for docs in dbfiles])
    
    dimension = doc_vectors.shape[1]

    index = faiss.IndexFlatL2(dimension)

    index.add(doc_vectors)
   
    return index

index = save_to_vectordb(document)

def rag_pipeline(ipPDF , index=index ,document=document):
    query_vec=embed(ipPDF).reshape(1,-1)
    k=5
    d,i = index.search(query_vec,k)
    retrive_docs = [document[idx] for idx in i[0]]
    context = "\n".join(retrive_docs)
    prompt = f""" 
    answer only using the context below
    context:{context}
    question:{ipPDF}
    """
    response = model.generate_content(prompt)

    return response.text




@app.get("/")
def home():
    return{
        "message":"server is running"
    }

@app.post("/query")
def chat(prompt:str):
    pipeline = rag_pipeline(prompt)
    return {
        "answer" :  pipeline
    }

@app.post("/uploadfile")
def pdffile(file:UploadFile=File(...),prompt:str=Form(...)):
    pdf_content= read_pdf(file.file)
    chunk = split_text(pdf_content)
    index = save_to_vectordb(chunk)
    print(prompt , "prompt")
    pipeline = rag_pipeline(prompt , index,chunk)
    return {
        "answer" :  pipeline
    }

    

