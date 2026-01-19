"""
GreenLaw API Routes
====================
Production API endpoints with security controls.

Security features:
- Input validation
- Rate limiting
- Audit logging
- Error handling
"""

from fastapi import APIRouter, HTTPException, Request
from backend.api.schemas import IncidentRequest, ComplaintResponse
from backend.services.classifier_service import classify_violation
from backend.services.rag_service import LawRAGService
from backend.services.llm_service import generate_legal_complaint
from backend.services.audit_service import check_rate_limit, log_incident, log_security_event
from backend.utils.validators import validate_description

router = APIRouter()
rag = LawRAGService()


@router.post("/analyze", response_model=ComplaintResponse)
def analyze_incident(request: IncidentRequest, req: Request):
    """
    Analyze an environmental incident and generate a legal complaint.
    
    Security controls:
    1. Rate limiting - prevents abuse
    2. Input validation - blocks malicious content
    3. Audit logging - ensures accountability
    
    Args:
        request: Incident description from user
        req: FastAPI request object for client info
        
    Returns:
        ComplaintResponse with violation type, laws, and complaint
    """
    # Get client identifier (for rate limiting and logging)
    client_id = req.client.host if req.client else "unknown"
    
    # Step 1: Check rate limit
    is_allowed, remaining = check_rate_limit(client_id)
    if not is_allowed:
        log_security_event("rate_limited", "Request blocked due to rate limit", client_id)
        raise HTTPException(
            status_code=429,
            detail="Too many requests. Please wait before trying again."
        )
    
    # Step 2: Validate input
    is_valid, error_message = validate_description(request.description)
    if not is_valid:
        log_security_event("validation_failed", error_message, client_id)
        raise HTTPException(
            status_code=400,
            detail=f"Invalid input: {error_message}"
        )
    
    # Step 3: Classify violation
    violation = classify_violation(request.description)
    
    # Step 4: Retrieve applicable laws (RAG)
    laws = rag.retrieve_relevant_laws(violation)
    
    # Step 5: Generate legal complaint
    result = generate_legal_complaint(request.description, laws)
    
    # Step 6: Audit logging
    log_incident(request.description, violation, laws, client_id)
    
    return {
        "violation_type": violation,
        "cited_laws": laws,
        "complaint_text": result["complaint_text"],
        "confidence_note": result["confidence_note"]
    }


@router.get("/health")
def health_check():
    """
    Health check endpoint for monitoring.
    """
    return {
        "status": "healthy",
        "service": "GreenLaw API",
        "version": "1.0.0"
    }
