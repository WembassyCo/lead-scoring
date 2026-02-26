from fastapi import FastAPI
from pydantic import BaseModel
from typing import Optional

app = FastAPI()

class LeadScoreRequest(BaseModel):
    email: str
    company_size: str  # small, medium, enterprise
    industry: str
    website_visits: int
    email_opens: int
    content_downloads: int
    referral_source: Optional[str] = None

@app.post("/lead/score")
def score_lead(req: LeadScoreRequest):
    score = 0

    # Website activity (0-30 points)
    score += min(req.website_visits * 2, 30)

    # Email engagement (0-20 points)
    score += req.email_opens

    # Content engagement (0-20 points)
    score += req.content_downloads * 5

    # Company size (0-15 points)
    size_scores = {"small": 5, "medium": 10, "enterprise": 15}
    score += size_scores.get(req.company_size, 0)

    # Referral bonus (0-15 points)
    if req.referral_source:
        score += 15

    # Determine priority
    priority = "cold"
    if score >= 80:
        priority = "hot"
    elif score >= 50:
        priority = "warm"

    return {
        "email": req.email,
        "score": score,
        "priority": priority,
        "max_score": 100
    }

@app.get("/lead/scores")
def get_all_scores():
    return {"leads": [], "count": 0}