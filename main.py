from fastapi import FastAPI
from pydantic import BaseModel

from app.rag.pipeline import medical_rag


# =========================
# App Config
# =========================

app = FastAPI(
    title="MedAI API",
    version="1.0.0",
    description="Medical AI Assistant powered by RAG + Gemini"
)


# =========================
# Request Model
# =========================

class QuestionRequest(BaseModel):
    question: str


# =========================
# Home Route
# =========================

@app.get("/")
def home():
    return {
        "message": "MedAI API Running 🚀"
    }


# =========================
# Ask Endpoint
# =========================

@app.post("/ask")
def ask(request: QuestionRequest):

    print("=" * 60)
    print("REQUEST OBJECT :", request)
    print("QUESTION VALUE :", request.question)
    print("=" * 60)

    if not request.question or not request.question.strip():
        return {
            "answer": "Please enter a valid question."
        }

    question = request.question.strip()

    try:
        answer = medical_rag(question)

        print("ANSWER:")
        print(answer)
        print("=" * 60)

        return {
            "question": question,
            "answer": answer
        }

    except Exception as e:

        print("RAG ERROR:", str(e))

        return {
            "answer": f"RAG Error: {str(e)}"
        }