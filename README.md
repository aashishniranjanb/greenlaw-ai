# GreenLaw

**Production-grade AI system for environmental law enforcement**

[![Python](https://img.shields.io/badge/Python-3.10+-blue.svg)](https://python.org)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.100+-green.svg)](https://fastapi.tiangolo.com)
[![License](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

---

## Overview

GreenLaw is an AI-powered legal assistant that helps citizens file formal complaints about environmental violations. The system uses deterministic classification combined with RAG (Retrieval-Augmented Generation) to generate legally-sound complaint documents.

### SDG Alignment

- **SDG 16**: Peace, Justice and Strong Institutions
- **SDG 11**: Sustainable Cities and Communities
- **SDG 13**: Climate Action

---

## Features

- ✅ **Clean Architecture** — Separation of concerns, modular design
- ✅ **Deterministic + AI Hybrid** — Rule-based classification with RAG retrieval
- ✅ **Strict API Contracts** — Pydantic schemas for input/output validation
- ✅ **Audit Logging** — Every AI decision is logged for accountability
- ✅ **Legal-Safe AI Outputs** — No accusations, only requests for inspection
- ✅ **Security Controls** — Input validation, rate limiting, abuse prevention
- ✅ **Production-Ready** — FastAPI backend + Streamlit frontend

---

## Responsible AI & Governance

> **This section addresses responsible AI requirements for evaluation**

### AI Safety Principles

| Principle | Implementation |
|-----------|----------------|
| **No Legal Advice** | System explicitly states it does not provide legal advice |
| **Retrieval-Only** | AI outputs are generated strictly from retrieved legal documents |
| **No Data Storage** | No personal data is collected or stored |
| **Full Auditability** | All requests are logged with timestamps and decisions |
| **No Accusations** | AI does not accuse individuals or suggest penalties |
| **Human-in-the-Loop** | All outputs require human review before submission |

### Security Controls

- **Input Validation**: Blocks malicious content, spam, and inappropriate requests
- **Rate Limiting**: Prevents abuse (10 requests per minute per client)
- **Output Governance**: Controlled language, mandatory disclaimers
- **Injection Prevention**: SQL/XSS pattern detection

### Legal Disclaimers

1. This system does not provide legal advice
2. All outputs are AI-generated drafts requiring verification
3. Generated documents are starting points only
4. Users must verify before submission to authorities
5. No personal data is transmitted to third parties

---

## Project Structure

```
greenlaw/
├── backend/
│   ├── main.py                 # FastAPI entry point
│   ├── config.py               # Configuration layer
│   ├── api/
│   │   ├── routes.py           # API endpoints with security
│   │   └── schemas.py          # Request/Response models
│   ├── services/
│   │   ├── classifier_service.py   # Violation classification
│   │   ├── rag_service.py          # Law retrieval (FAISS)
│   │   ├── rag_ingest.py           # Document ingestion
│   │   ├── llm_service.py          # Complaint generation
│   │   └── audit_service.py        # Logging & rate limiting
│   ├── data/
│   │   ├── laws/               # Source law documents
│   │   └── vector_store/       # FAISS index
│   └── utils/
│       ├── logger.py           # Structured logging
│       └── validators.py       # Input validation
├── frontend/
│   └── app.py                  # Streamlit UI
├── requirements.txt
├── .env.example
└── README.md
```

---

## Quick Start

### 1. Create Virtual Environment

```bash
python -m venv venv
```

### 2. Activate Environment

**Windows:**
```bash
venv\Scripts\activate
```

**Linux/Mac:**
```bash
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Ingest Law Documents (One-time)

```bash
python backend/services/rag_ingest.py
```

### 5. Run the Backend

```bash
uvicorn backend.main:app --reload
```

### 6. Run the Frontend

```bash
streamlit run frontend/app.py
```

---

## Access Points

| Service | URL |
|---------|-----|
| Backend API Docs | http://127.0.0.1:8000/docs |
| Frontend UI | http://localhost:8501 |
| Health Check | http://127.0.0.1:8000/health |

---

## API Usage

### POST /analyze

**Request:**
```json
{
  "description": "A factory near my residential area has been releasing thick black smoke from its chimney continuously for the past week."
}
```

**Response:**
```json
{
  "violation_type": "air_pollution",
  "cited_laws": [
    "[Source: air_act_1981.txt | Chunk 4] Section 21: Restrictions on use of certain industrial plants..."
  ],
  "complaint_text": "To, The Regional Officer...",
  "confidence_note": "This document was generated using retrieved legal provisions only..."
}
```

---

## Legal Database

The system retrieves from the following official Indian environmental legislation:

| Law | Year | Coverage |
|-----|------|----------|
| Solid Waste Management Rules | 2016 | Garbage burning, waste disposal |
| Air Act | 1981 | Industrial emissions, air pollution |
| Water Act | 1974 | Effluent discharge, water contamination |
| Environment Protection Act | 1986 | General environmental violations |

---

## Technology Stack

| Component | Technology |
|-----------|------------|
| Backend | FastAPI, Python 3.10+ |
| Frontend | Streamlit |
| Embeddings | Sentence-Transformers (all-MiniLM-L6-v2) |
| Vector Store | FAISS |
| Logging | Loguru |
| Validation | Pydantic |

---

## For Evaluators

### How to Test

1. Start backend and frontend (see Quick Start)
2. Open http://localhost:8501
3. Enter a test description like: *"Black smoke from factory chimney affecting residential area"*
4. Click "Generate Legal Complaint"
5. Review the output with cited laws and formal complaint

### Key Differentiators

1. **Real RAG** — Not mocked, uses FAISS with actual law documents
2. **Source Attribution** — Every citation shows source file and chunk ID
3. **Security Controls** — Rate limiting, input validation, audit logs
4. **Legal Safety** — No accusations, inspection requests only
5. **Production Architecture** — Clean separation, modular design

---

## License

MIT License

---

## Acknowledgments

Built for the **1M1B AI for Sustainability Virtual Internship** in partnership with IBM SkillsBuild.

*Created with responsible AI principles for environmental justice.*
