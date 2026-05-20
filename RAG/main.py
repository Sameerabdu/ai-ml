import faiss
import numpy as np
import google.generativeai as genai

genai.configure(api_key="AIzaSyD7TM-h8iukt9oBCOWzOTdpmh7OllY9Zts")


text = "RAG is a powerful AI method used for retrieval..."

def split_text(text, chunk_size=100):
    return[text[i:i+chunk_size] for i in range(0,len(text),chunk_size)]

docs = split_text(text)

embeddings = []

for doc in docs:
    result = genai.embed_content(
        model="gemini-embedding-001",
        content=doc
    )
    embeddings.append(result["embedding"])

print(embeddings,"embeddings")
dimension = len(embeddings[0])
index = faiss.IndexFlatL2(dimension)

index.add(np.array(embeddings).astype('float32'))

query = "what is RAG?"

query_vec = genai.embed_content(
    model="gemini-embedding-001",
    content=query
)["embedding"]

D,I = index.search(np.array([query_vec]).astype('float32'),k=2)

retrived_docs = [docs[i] for i in I[0]]

model = genai.GenerativeModel("gemini-flash-lite-latest")

context = " ".join(retrived_docs)

response = model.generate_content(
    query + "\n" + context
)

print(response.text)


