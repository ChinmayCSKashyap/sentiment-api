from fastapi import FastAPI
from pydantic import BaseModel
from typing import List

app = FastAPI()

class Sentences(BaseModel):
    sentences: List[str]

positive_words = ["love","great","good","happy","awesome","amazing","excellent"]
negative_words = ["bad","terrible","sad","awful","hate","worst","horrible"]

def get_sentiment(sentence):
    s = sentence.lower()

    pos = sum(word in s for word in positive_words)
    neg = sum(word in s for word in negative_words)

    if pos > neg:
        return "happy"
    elif neg > pos:
        return "sad"
    else:
        return "neutral"

@app.post("/sentiment")
def sentiment(data: Sentences):

    results = []

    for sentence in data.sentences:
        results.append({
            "sentence": sentence,
            "sentiment": get_sentiment(sentence)
        })

    return {"results": results}