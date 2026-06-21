from fastapi import FastAPI, Query
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import csv

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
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


@app.get("/")
def root():
    return {"status": "ok"}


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
        "good", "happy", "amazing", "wonderful",
        "fantastic", "best", "like", "enjoy"
    ]

    sad_words = [
        "hate", "terrible", "awful", "bad",
        "sad", "worst", "horrible", "angry",
        "upset", "disappointed", "poor"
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
                "sentence": sentence,
                "sentiment": get_sentiment(sentence)
            }
            for sentence in req.sentences
        ]
    }