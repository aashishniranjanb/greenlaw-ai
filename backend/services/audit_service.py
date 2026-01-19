"""
GreenLaw Audit Service
=======================
Logging and rate limiting for accountability and abuse prevention.

Features:
- Request rate limiting (no external dependencies)
- Audit logging for every AI decision
- Request tracking for analytics
"""

import time
from backend.utils.logger import logger

# In-memory request tracking (production would use Redis)
REQUEST_LOG: dict[str, list[float]] = {}

# Rate limit configuration
RATE_LIMIT = 10     # Maximum requests per time window
TIME_WINDOW = 60    # Time window in seconds


def check_rate_limit(client_id: str = "default") -> tuple[bool, int]:
    """
    Check if client has exceeded rate limit.
    
    Args:
        client_id: Identifier for the client (IP, session, etc.)
        
    Returns:
        Tuple of (is_allowed, remaining_requests)
    """
    now = time.time()
    
    # Initialize client log if not exists
    if client_id not in REQUEST_LOG:
        REQUEST_LOG[client_id] = []
    
    # Clean old entries outside time window
    REQUEST_LOG[client_id] = [
        t for t in REQUEST_LOG[client_id]
        if now - t < TIME_WINDOW
    ]
    
    # Check if limit exceeded
    current_count = len(REQUEST_LOG[client_id])
    remaining = RATE_LIMIT - current_count
    
    if current_count >= RATE_LIMIT:
        logger.warning(f"Rate limit exceeded for client: {client_id}")
        return False, 0
    
    # Record this request
    REQUEST_LOG[client_id].append(now)
    
    return True, remaining - 1


def log_incident(description: str, violation: str, laws: list[str], client_id: str = "anonymous") -> None:
    """
    Log incident analysis for audit trail.
    Every AI decision must be traceable.
    
    Args:
        description: Original incident description
        violation: Classified violation type
        laws: Retrieved legal provisions
        client_id: Client identifier
    """
    # Truncate description for log readability
    desc_preview = description[:100] + "..." if len(description) > 100 else description
    
    logger.info(
        f"AUDIT | Client={client_id} | "
        f"Violation={violation} | "
        f"Laws={len(laws)} citations | "
        f"Description={desc_preview}"
    )


def log_security_event(event_type: str, details: str, client_id: str = "anonymous") -> None:
    """
    Log security-related events.
    
    Args:
        event_type: Type of security event (validation_failed, rate_limited, etc.)
        details: Additional details about the event
        client_id: Client identifier
    """
    logger.warning(
        f"SECURITY | Type={event_type} | "
        f"Client={client_id} | "
        f"Details={details}"
    )


def get_request_stats() -> dict:
    """
    Get current request statistics for monitoring.
    
    Returns:
        Dictionary with request stats
    """
    now = time.time()
    active_clients = 0
    total_requests = 0
    
    for client_id, timestamps in REQUEST_LOG.items():
        active_timestamps = [t for t in timestamps if now - t < TIME_WINDOW]
        if active_timestamps:
            active_clients += 1
            total_requests += len(active_timestamps)
    
    return {
        "active_clients": active_clients,
        "total_requests_in_window": total_requests,
        "rate_limit": RATE_LIMIT,
        "time_window_seconds": TIME_WINDOW
    }
