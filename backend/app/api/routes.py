from fastapi import APIRouter
from app.schemas.interaction_schema import ChatRequest
from app.agent.graph import build_graph
from app.db import SessionLocal
from app.models.interaction import Interaction
import re


router = APIRouter()
graph = build_graph()

@router.post("/chat")
def chat(req: ChatRequest):
    try:
        result = graph.invoke({"input": req.message})
    except Exception as e:
        print("GRAPH ERROR:", str(e))
        result = {}

    if not result:
        print("GRAPH RETURNED NONE")

    data = (result or {}).get("data", {})

    return {"data": data}

@router.get("/interactions")
def get_interactions():
    db = SessionLocal()
    data = db.query(Interaction).all()
    db.close()

    return [
        {
            "id": i.id,
            "hcp_name": i.hcp_name,
            "interaction_type": i.interaction_type,
            "summary": i.summary,
            "sentiment": i.sentiment,
            "follow_up": i.follow_up,
        }
        for i in data
    ]

@router.put("/interaction/{id}")
def update_interaction(id: int, data: dict):
    db = SessionLocal()

    interaction = db.query(Interaction).filter(Interaction.id == id).first()

    if not interaction:
        return {"error": "Not found"}

    interaction.hcp_name = data.get("hcp_name", interaction.hcp_name)
    interaction.interaction_type = data.get("interaction_type", interaction.interaction_type)
    interaction.summary = data.get("summary", interaction.summary)
    interaction.sentiment = data.get("sentiment", interaction.sentiment)
    interaction.follow_up = data.get("follow_up", interaction.follow_up)

    db.commit()
    db.refresh(interaction)

    return {
        "message": "Updated",
        "data": {
            "id": interaction.id,
            "hcp_name": interaction.hcp_name,
            "interaction_type": interaction.interaction_type,
            "summary": interaction.summary,
            "sentiment": interaction.sentiment,
            "follow_up": interaction.follow_up,
        }
    }