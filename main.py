from fastapi import FastAPI, HTTPException, Request
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List
from collections import defaultdict

app = FastAPI()

# Enable CORS for the grader
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Assigned variables
API_KEY = "ak_5ewabn8ftcqwhoxxil2jn84h"
MY_EMAIL = "22ds2000150@ds.study.iitm.ac.in" # using the email you provided earlier

# Pydantic models for request body validation
class Event(BaseModel):
    user: str
    amount: float
    ts: int

class AnalyticsRequest(BaseModel):
    events: List[Event]

@app.post("/analytics")
async def run_analytics(payload: AnalyticsRequest, request: Request):
    # Auth Check: Read X-API-Key header (FastAPI lowercases header keys)
    client_api_key = request.headers.get("x-api-key")
    
    if not client_api_key or client_api_key != API_KEY:
        raise HTTPException(status_code=401, detail="Unauthorized")
    
    events = payload.events
    
    # 1. Total events
    total_events = len(events)
    
    unique_users = set()
    revenue = 0.0
    user_positive_revenue = defaultdict(float)
    
    for event in events:
        # 2. Unique users
        unique_users.add(event.user)
        
        # 3. Revenue (Sum of positive amounts only)
        if event.amount > 0:
            revenue += event.amount
            user_positive_revenue[event.user] += event.amount
            
    # 4. Top user (User with highest positive-amount total)
    top_user = ""
    max_revenue = -1.0
    
    for user, rev in user_positive_revenue.items():
        if rev > max_revenue:
            max_revenue = rev
            top_user = user
            
    return {
        "email": MY_EMAIL,
        "total_events": total_events,
        "unique_users": len(unique_users),
        "revenue": revenue,
        "top_user": top_user
    }
