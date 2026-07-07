from fastapi import FastAPI, Header, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List

app = FastAPI()

# -----------------------------
# Configuration
# -----------------------------
EMAIL = "24ds3000047@ds.study.iitm.ac.in"
API_KEY = "ak_0d5c16nfzmirkwl0gqpuaar7"

# -----------------------------
# CORS
# -----------------------------
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],   # Allowed as per question
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# -----------------------------
# Request Models
# -----------------------------
class Event(BaseModel):
    user: str
    amount: float
    ts: int


class AnalyticsRequest(BaseModel):
    events: List[Event]


# -----------------------------
# Home Endpoint
# -----------------------------
@app.get("/")
def home():
    return {"message": "Analytics API is running"}


# -----------------------------
# Analytics Endpoint
# -----------------------------
@app.post("/analytics")
def analytics(
    data: AnalyticsRequest,
    x_api_key: str = Header(None)
):
    # -------------------------
    # API Key Validation
    # -------------------------
    if x_api_key != API_KEY:
        raise HTTPException(
            status_code=401,
            detail="Invalid API Key"
        )

    # -------------------------
    # Total Events
    # -------------------------
    total_events = len(data.events)

    # -------------------------
    # Unique Users
    # -------------------------
    unique_users = len(set(event.user for event in data.events))

    # -------------------------
    # Revenue
    # Only positive amounts
    # -------------------------
    revenue = sum(
        event.amount
        for event in data.events
        if event.amount > 0
    )

    # -------------------------
    # Top User
    # -------------------------
    user_totals = {}

    for event in data.events:

        if event.amount > 0:

            user_totals[event.user] = (
                user_totals.get(event.user, 0)
                + event.amount
            )

    top_user = ""

    if user_totals:
        top_user = max(
            user_totals,
            key=user_totals.get
        )

    # -------------------------
    # Response
    # -------------------------
    return {
        "email": EMAIL,
        "total_events": total_events,
        "unique_users": unique_users,
        "revenue": revenue,
        "top_user": top_user
    }