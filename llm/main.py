from fastapi import FastAPI
import google.generativeai as genai
import json
from google.generativeai.types import GenerationConfig
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()
origins = ["*"]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

genai.configure(api_key="AIzaSyD7TM-h8iukt9oBCOWzOTdpmh7OllY9Zts")

for model in genai.list_models():
    print(model.name)

model=genai.GenerativeModel("gemini-flash-lite-latest")

@app.get("/")
def home():
    return{
        "message":"server is running"
    }

@app.post("/chat")
def chat(prompt :str):
    wants_json= "json" in prompt.lower()

    if wants_json:
        config= GenerationConfig(response_mime_type="application/json")
    else:
        config=GenerationConfig()

    res= model.generate_content(prompt,generation_config=config)
    print(res.text)

    if wants_json:
       data = json.loads(res.text)
       return{
      "reply": data
        }
    else:
        return{"reply":res.text}