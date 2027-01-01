from fastapi import FastAPI
from pydantic import BaseModel, Field
from fastapi import FastAPI, HTTPException
from urllib import request

app=FastAPI(
    title="AI Study Assistant",
    description="A simple API for the AI Study Assistant"
    )

class ChatRequest(BaseModel):
    message: str= Field(
        ...,
        min_length=1,
        max_length=2000,

    )
class ChatResponse(BaseModel):
    answer: str
    mode: str

class QuizRequest(BaseModel):
    topic: str = Field(
        ...,
        min_length=1, 
        max_length=200
    )
    num_questions: int = Field(
        default=3,
        ge=1,
        le=10,
    )
class summarisRequest(BaseModel):
    text: str = Field(
        ...,
        min_length=10,
        max_length=5000
    )
    max_bullets: int = Field(
        default=3,
        ge=1,
        le=5
    )

@app.post("/summarize")
def summarize(request: summarisRequest):
    words=request.text.split()
    # Here you would implement the logic to summarize the text and generate bullet points.
    # For now, we will just return a placeholder response.
    return {
        "summary": [
            "This is a placeholder summary.", "The real AI summary will be connected later."
            ][:request.max_bullets],
        "word_count": len(words),
        "mode": "placeholder",
    }

"""@app.post("/chat")
def chat(request: ChatRequest):

    return {
        "answer": f"You said: {request.message}",
        "mode": "placeholder"
    } """
   
@app.post("/chat", response_model=ChatResponse)
def chat(request: ChatRequest):
    cleaned_message = request.message.strip()
    if not cleaned_message:
        raise HTTPException(status_code=400, detail="Message cannot be empty or whitespace.")
    # Here you would implement the logic to process the message and generate a response.
    # For now, we will just echo back the message.
    return{
        "answer": f"You said: {cleaned_message}",
        "mode": "placeholder"
    }
@app.post("/quiz")
def generate_quiz(request:QuizRequest):

    questions = []

    for i in range(1, request.num_questions + 1):
        questions.append({
            "question": f"question {i} about {request.topic}",
            "options": ["Option A", "Option B", "Option C", "Option D"],
            "answer": "Option A"
        })

        return {
            "topic": request.topic,
            "num_questions": request.num_questions,
            "questions": questions
        }

@app.get("/hello")
def say_hello():
    return {
        
        "message": "Hello, welcome to the AI Study Assistant!"
        
        }

@app.get("/")
def root():
    return {
        
        "message": "Welcome to the AI Study Assistant!"
        
        }


@app.get("/about")
def say_about():
    return {
        
        "project": "AI Study Assistant",
        "developer": "Rania",
        "purpose": "This API is designed to assist students in their studies "
        
        }

"""@app.post("/chat")
def chat(request: ChatRequest):
    return {
        "answer": f"You said: {request.message}",
        "mode": "placeholder"
    } """

