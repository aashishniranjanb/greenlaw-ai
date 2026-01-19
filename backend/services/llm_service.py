"""
GreenLaw LLM Service
=====================
Controlled legal document generation with governance.

This is NON-AUTONOMOUS AI:
- Uses only retrieved legal text
- No assumptions or accusations
- Explicit disclaimers
- Safe, neutral language
"""


def generate_legal_complaint(incident: str, laws: list[str]) -> dict:
    """
    Generate a formal legal complaint document.
    
    Uses template-based generation with:
    - Explicit disclaimers
    - Neutral language (no accusations)
    - Request for inspection (not demand for action)
    - Clear attribution of sources
    
    Args:
        incident: User's description of the incident
        laws: List of retrieved legal provisions
        
    Returns:
        Dictionary with complaint_text and confidence_note
    """
    # Format legal provisions
    if laws:
        law_text = "\n\n".join(f"• {law}" for law in laws)
    else:
        law_text = "No specific provisions retrieved. Please consult legal authorities."
    
    # Professional, legally-safe complaint template
    complaint = f"""
To,
The Regional Officer,
State Pollution Control Board
[District/City]

Subject: Request for Inspection Regarding Suspected Environmental Concern

Respected Sir/Madam,

I, an environmentally concerned citizen, wish to bring to your attention a suspected
environmental concern observed at a location in my vicinity.

SECTION 1: OBSERVED INCIDENT (CITIZEN OBSERVATION ONLY)
--------------------------------------------------------
{incident}

SECTION 2: POTENTIALLY RELEVANT LEGAL PROVISIONS
-------------------------------------------------
The following provisions have been retrieved from official Indian environmental
legislation and may be relevant to the above observation:

{law_text}

SECTION 3: REQUEST FOR ACTION
-----------------------------
This submission is intended solely to request inspection and verification by the
competent authority. The undersigned is not making any accusations or conclusions
regarding the incident described above.

I kindly request the concerned authority to:
1. Conduct a preliminary inspection of the reported location
2. Verify whether any environmental regulations may have been contravened
3. Take appropriate action as deemed necessary under applicable laws

SECTION 4: DECLARATION
----------------------
I hereby declare that the information provided above is based on my personal
observation and is submitted in good faith for verification by the appropriate
authorities. I understand that making false complaints is punishable under law.

Yours sincerely,

_________________________
[Signature of Complainant]

Name: _________________________
Address: _________________________
Contact: _________________________
Date: _________________________

---
Note: This document was generated using an AI-assisted legal drafting system.
All legal provisions cited above were retrieved from official government documents.
This is a draft for review and should be verified before submission.
---
"""

    confidence_note = (
        "This document was generated using retrieved legal provisions from official "
        "Indian environmental legislation only. No assumptions, accusations, or "
        "personal judgments were made by the AI system. The complainant must verify "
        "all information and add personal details before submission."
    )

    return {
        "complaint_text": complaint.strip(),
        "confidence_note": confidence_note
    }
