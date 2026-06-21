from fastapi import FastAPI, Query
from fastapi.middleware.cors import CORSMiddleware
import csv
from pydantic import BaseModel

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["GET"],
    allow_headers=["*"],
)

students = []

with open("q-fastapi.csv", newline="", encoding="utf-8") as f:
    reader = csv.DictReader(f)
    for row in reader:
        students.append({
            "studentId": int(row["studentId"]),
            "class": row["class"]
        })

@app.get("/api")
def get_students(class_: list[str] | None = Query(None, alias="class")):
    if class_:
        return {
            "students": [
                s for s in students
                if s["class"] in class_
            ]
        }

    return {"students": students}

class SentimentRequest(BaseModel):
    sentences: list[str]

def get_sentiment(text: str) -> str:
    text = text.lower()

    happy_words = [
        "love", "great", "awesome", "excellent",
        "good", "happy", "amazing", "wonderful"
    ]

    sad_words = [
        "hate", "terrible", "awful", "bad",
        "sad", "worst", "horrible", "angry"
    ]

    if any(word in text for word in happy_words):
        return "happy"

    if any(word in text for word in sad_words):
        return "sad"

    return "neutral"

@app.post("/sentiment")
def sentiment(req: SentimentRequest):
    return {
        "results": [
            {
                "sentence": s,
                "sentiment": get_sentiment(s)
            }
            for s in req.sentences
        ]
    }