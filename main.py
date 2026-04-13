from fastapi import FastAPI
from pydantic import BaseModel
from transformers import pipeline

app = FastAPI()

sentiment_pipeline = pipeline("sentiment-analysis")

# Define a request body model
class TextInput(BaseModel):
    text: str

@app.get("/")
def home():
    return {"message": "Sentiment API is running"}

@app.post("/analyze")
def analyze_sentiment(input: TextInput):
    result = sentiment_pipeline(input.text)
    return {"text": input.text, "sentiment": result}