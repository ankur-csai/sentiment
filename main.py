from fastapi import FastAPI
from pydantic import BaseModel
from typing import List

app = FastAPI()

class SentimentRequest(BaseModel):
    sentences: List[str]

class SentimentResult(BaseModel):
    sentence: str
    sentiment: str

class SentimentResponse(BaseModel):
    results: List[SentimentResult]

# Rule-based sentiment analysis
HAPPY_WORDS = {
    "love", "great", "excellent", "amazing", "wonderful", "fantastic", "good",
    "best", "happy", "joy", "excited", "awesome", "beautiful", "perfect",
    "brilliant", "superb", "delightful", "pleased", "glad", "positive",
    "nice", "like", "enjoy", "recommend", "impressive", "outstanding",
    "incredible", "magnificent", "splendid", "terrific", "yay", "wow"
}

SAD_WORDS = {
    "terrible", "awful", "horrible", "bad", "worst", "hate", "disgusting",
    "disappointing", "sad", "angry", "furious", "frustrated", "poor",
    "pathetic", "useless", "broken", "failed", "waste", "annoying",
    "dreadful", "miserable", "unhappy", "depressed", "upset", "hate",
    "dislike", "regret", "unfortunately", "problem", "issue", "wrong",
    "never", "difficult", "hard", "painful", "ugly", "bitter"
}

def analyze_sentiment(text: str) -> str:
    words = text.lower().split()
    # Remove punctuation from words
    clean_words = []
    for w in words:
        clean_words.append(w.strip(".,!?;:'\"()[]"))
    
    happy_count = sum(1 for w in clean_words if w in HAPPY_WORDS)
    sad_count = sum(1 for w in clean_words if w in SAD_WORDS)
    
    if happy_count > sad_count:
        return "happy"
    elif sad_count > happy_count:
        return "sad"
    else:
        return "neutral"

@app.post("/sentiment", response_model=SentimentResponse)
def sentiment(request: SentimentRequest):
    results = []
    for sentence in request.sentences:
        sentiment = analyze_sentiment(sentence)
        results.append(SentimentResult(sentence=sentence, sentiment=sentiment))
    return SentimentResponse(results=results)

@app.get("/")
def root():
    return {"status": "ok", "message": "Sentiment Analysis API"}
