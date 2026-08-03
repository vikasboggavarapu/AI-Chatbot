import os

from dotenv import load_dotenv
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from groq import Groq
from pydantic import BaseModel

load_dotenv()


app = FastAPI()


client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)


app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://127.0.0.1:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class ChatRequest(BaseModel):
    message: str


@app.get("/")
def home():
    return {"message" : "Backend is running"}

@app.post("/chat")
def chat(request : ChatRequest):
 response = client.chat.completions.create(
    model = "openai/gpt-oss-120b",
    messages=[
        {
         "role": "user",
         "content": request.message
        }
    ],
)
 return {
     "response" : response.choices[0].message.content
   }

