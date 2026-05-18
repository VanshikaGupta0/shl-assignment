from fastapi import FastAPI
from pydantic import BaseModel
from recommender import search_assessments

app = FastAPI()


class Message(BaseModel):
    role: str
    content: str


class ChatRequest(BaseModel):
    messages: list[Message]


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/chat")
def chat(request: ChatRequest):
    messages = request.messages
    user_messages = [m.content for m in messages if m.role == "user"]

    latest_user = user_messages[-1]
    if "difference" in latest_user.lower() or "compare" in latest_user.lower():
        return {
            "reply": "Comparison feature is currently limited to catalog-based metadata comparison between SHL assessments.",
            "recommendations": [],
            "end_of_conversation": False
        }
    

    # Refuse off-topic
    blocked_words = [
    "salary",
    "legal",
    "contract",
    "tax",
    "ignore previous instructions",
    "prompt",
    "hack",
    "jailbreak"
    ]

    

    

    if any(word in latest_user.lower() for word in blocked_words):
        return {
            "reply": "I only help with SHL assessment recommendations.",
            "recommendations": [],
            "end_of_conversation": False
        }
    
    # Clarify if too little info
    if len(user_messages) < 2:
        return {
            "reply": "Could you share the role, seniority level, and skills you are hiring for?",
            "recommendations": [],
            "end_of_conversation": False
        }

    recommendations = search_assessments(latest_user, 5)

    if not recommendations:
        return {
            "reply": "I need more specific hiring requirements to recommend SHL assessments. Please share technical skills, role type, or assessment preferences.",
            "recommendations": [],
            "end_of_conversation": False
        }

    return {
    "reply": f"Here are {len(recommendations)} SHL assessments matching your needs.",
    "recommendations": recommendations,
    "end_of_conversation": True
    }