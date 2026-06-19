from pydantic import BaseModel, Field


class IncidentRequest(BaseModel):
    incident_type: str = Field(
        default="Unknown",
        description="Type of incident such as Docker, Nginx, CI/CD, Linux, Database, or Unknown"
    )
    logs: str = Field(
        min_length=10,
        description="Server logs, error messages, deployment logs, or incident notes"
    )


class IncidentResponse(BaseModel):
    analysis: str
    rule_based_findings: list[str]


class HealthResponse(BaseModel):
    status: str
    message: str