from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List
import datetime

app = FastAPI(title="OceanGrid Ship Server API")

# --- DATA MODELS (Matching our Flutter App) ---
class MessageSyncItem(BaseModel):
    id: str
    sender_id: str
    channel_id: str
    content: str
    created_at: str

# --- IN-MEMORY DATABASE FOR PROTOTYPING ---
# Later we will connect this to its own SQLite file on the laptop
master_messages_db = []

# --- API ENDPOINTS ---
@app.get("/")
def read_root():
    return {"status": "online", "system": "OceanGrid Local Server"}

@app.post("/api/sync/messages")
def sync_messages(messages: List[MessageSyncItem]):
    print(f"\n[SYNC TRIGGERED] Received {len(messages)} messages from mobile device.")
    
    synced_count = 0
    for msg in messages:
        # Prevent duplicates
        if not any(existing.id == msg.id for existing in master_messages_db):
            master_messages_db.append(msg)
            print(f" -> Saved: [{msg.channel_id}] {msg.sender_id}: {msg.content}")
            synced_count += 1
            
    return {"status": "success", "synced_count": synced_count, "timestamp": datetime.datetime.now().isoformat()}

@app.get("/api/messages")
def get_all_messages():
    return {"messages": master_messages_db}