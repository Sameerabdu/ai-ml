import faiss
import numpy as np
import google.generativeai as genai

genai.configure(api_key="AIzaSyD7TM-h8iukt9oBCOWzOTdpmh7OllY9Zts")


model = genai.GenerativeModel("gemini-flash-lite-latest")


documents = ["fast api is a modern python web frame work " , "faiss  is used for similarity search.","embedding convert text into vectors .", "RAG stands for retrival augmentation generation"]


def embed(text):
    result = genai.embed_content(
        model="gemini-embedding-001",
        content=text
    )
    return np.array(result["embedding"],dtype="float32")

doc_vectors = np.array([ embed(doc) for doc in documents])

dimension = doc_vectors.shape[1]

index = faiss.IndexFlatL2(dimension)

index.add(doc_vectors)

def rag_pipeline(query):
    query_vec = embed(query).reshape(1,-1)
    k=3
    d,i = index.search(query_vec,k)
    retrive_docs= [ documents[idx] for idx in i[0] ]
    context = "\n".join(retrive_docs)
    prompt = f""" 
    answer only using the context below
    context:{context}
    question:{query}
    """
    response = model.generate_content(prompt)

    print(response.text)


rag_pipeline("who is pinky mathew?")