"""
Knowledge Base API - Backend
"""
import sys
sys.path.append("C:/Users/moncl/.openclaw/workspace/knowledge")

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import Optional, List
import database

app = FastAPI(title="Knowledge Base API")

# Enable CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class Topic(BaseModel):
    id: str
    tema: str
    dominio: Optional[str] = None
    hipotesis: Optional[str] = None
    resumen: Optional[str] = None
    conclusion: Optional[str] = None
    score_calidad: Optional[float] = 0
    fecha: Optional[str] = None
    content: Optional[str] = ""

@app.get("/")
def root():
    return {"status": "ok", "message": "Knowledge Base API"}

@app.get("/topics")
def list_topics(limit: int = 50):
    topics = database.get_topics(limit)
    return {"topics": topics, "total": len(topics)}

@app.get("/topics/{topic_id}")
def get_topic(topic_id: str):
    topic = database.get_topic(topic_id)
    if not topic:
        raise HTTPException(status_code=404, detail="Topic not found")
    return topic

@app.post("/topics")
def create_topic(topic: Topic):
    data = topic.dict()
    if database.add_topic(data):
        return {"status": "created", "topic": data}
    raise HTTPException(status_code=500, detail="Failed to create topic")

@app.delete("/topics/{topic_id}")
def delete_topic(topic_id: str):
    if database.delete_topic(topic_id):
        return {"status": "deleted"}
    raise HTTPException(status_code=404, detail="Topic not found")

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8001)
