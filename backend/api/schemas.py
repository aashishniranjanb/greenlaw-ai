from pydantic import BaseModel, Field


class IncidentRequest(BaseModel):
    description: str = Field(..., min_length=30)


class ComplaintResponse(BaseModel):
    violation_type: str
    cited_laws: list[str]
    complaint_text: str
    confidence_note: str
