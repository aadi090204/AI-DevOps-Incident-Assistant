from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.incident_analyzer import analyze_incident
from app.schemas import IncidentRequest, IncidentResponse, HealthResponse


app = FastAPI(
    title="AI DevOps Incident Assistant",
    description="AI-powered DevOps troubleshooting assistant for Docker, Nginx, Linux, CI/CD, and deployment logs.",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://127.0.0.1:5173"
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/health", response_model=HealthResponse)
def health_check():
    return {
        "status": "ok",
        "message": "AI DevOps Incident Assistant backend is running"
    }


@app.post("/analyze", response_model=IncidentResponse)
def analyze_logs(request: IncidentRequest):
    result = analyze_incident(
        incident_type=request.incident_type,
        logs=request.logs
    )

    return IncidentResponse(
        analysis=result["analysis"],
        rule_based_findings=result["rule_based_findings"]
    )