from fastapi import FastAPI
app=FastAPI(
    title="AI Study Assistant",
    description="A simple API for the AI Study Assistant"
    )
@app.get("/hello")
def say_hello():
    return {
        
        "message": "Hello, welcome to the AI Study Assistant!"
        
        }
