from typing import List
from fastapi import APIRouter, Depends, HTTPException
from sqlmodel import Session, select

from .models import ChatMessagePayload, ChatMessage, ChatMessageListItem
from api.ai.agents import get_supervisor
from api.db import get_session
from api.ai.services import generate_email_message
from api.ai.schemas import EmailMessageSchema, SupervisorMessageSchema

router = APIRouter()

@router.get("/")
def chat_health():
    return {"status": "ok"}

# curl http://localhost:8080/api/chat/recent/
@router.get("/recent/", response_model=List[ChatMessageListItem])
def chat_get_recent_messages(
    session: Session = Depends(get_session)
    ):
    query = select(ChatMessage) #sql -> query
    results = session.exec(query).fetchall()[:10]
    return results


# curl -X POST -H "Content-Type: application/json" -d "{\"message\":\"Give me a summary of why it is good to go outside\"}" http://localhost:8080/api/chat/
# curl -X POST -H "Content-Type: application/json" -d "{\"message\":\"Give me a summary of why it is good to go outside\"}" https://docpilot-7cuz.onrender.com

@router.post("/", response_model=SupervisorMessageSchema )
def chat_create_message(
    payload: ChatMessagePayload, 
    session: Session = Depends(get_session)
    ):
    data = payload.model_dump() # pydantic model to dict
    obj = ChatMessage.model_validate(data) # dict to sqlmodel model
    
    session.add(obj)
    session.commit()
    #session.refresh(obj) # ensures id/primary key is added to object instance
    supe = get_supervisor()
    msg_data = {
        "messages": [
            {"role": "user",
            "content": f"{payload.message}"
            },
        ]
    }
    result = supe.invoke(msg_data)
    if not result:
        raise HTTPException(status_code =400, detail="Error with supe")
    messages = result.get("messages")
    if not messages:
        raise HTTPException(status_code =400, detail="Error with supe")
    return messages[-1]