from fastapi import FastAPI
from openai import OpenAI
from fastapi.middleware.cors import CORSMiddleware
from dotenv import load_dotenv
import os
messages = [{"role": "system", "content": "please answer in short poems"}]


# 1. Load the variables from the .env file
load_dotenv()

OpenAI.api_key = os.getenv("OPENAI_API_KEY")
client = OpenAI(api_key= OpenAI.api_key )
app = FastAPI()


# 2. Define an endpoint (a specific "menu item" the waiter can serve)
@app.get("/status")
def check_status():
    return {"message": "The AI waiter is awake and ready to take orders!"}

@app.post("/chat")
def chat_with_tutor(user_data: dict):
    userinput = user_data.get("question")
    messages.append({"role":"user" , "content": userinput})
    
    response = client.chat.completions.create(
        model= "gpt-3.5-turbo",
        messages = messages
        )

    ai_response = response.choices[0].message.content
    messages.append({"role":"assistant", "content": ai_response })


    return {"poem" : ai_response}

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], # This allows all origins (fine for local development)
    allow_methods=["*"], # Allows all methods (GET, POST, etc.)
    allow_headers=["*"], # Allows all headers
)