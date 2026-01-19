"""
GreenLaw Frontend
==================
Production-grade Streamlit UI for environmental law enforcement.

This frontend:
- Collects incident descriptions from citizens
- Calls the backend API for analysis
- Displays results with proper legal disclaimers
- Handles errors gracefully

Run: streamlit run frontend/app.py
"""

import streamlit as st
import requests

# Configuration
API_URL = "http://127.0.0.1:8000/analyze"

# Page Configuration
st.set_page_config(
    page_title="GreenLaw - Environmental Law Assistant",
    page_icon="🌱",
    layout="centered",
    initial_sidebar_state="collapsed"
)

# Custom CSS for professional styling
st.markdown("""
<style>
    /* Main container styling */
    .main {
        background: linear-gradient(135deg, #f5f7fa 0%, #e8f5e9 100%);
    }
    
    /* Header styling */
    .stTitle {
        color: #1b5e20 !important;
    }
    
    /* Success box styling */
    .success-box {
        background: linear-gradient(135deg, #e8f5e9 0%, #c8e6c9 100%);
        padding: 1.5rem;
        border-radius: 12px;
        border-left: 4px solid #2e7d32;
        margin: 1rem 0;
    }
    
    /* Law citation styling */
    .law-citation {
        background: #fff;
        padding: 1rem;
        border-radius: 8px;
        border: 1px solid #c8e6c9;
        margin: 0.5rem 0;
        font-family: 'Georgia', serif;
    }
    
    /* Disclaimer styling */
    .disclaimer-box {
        background: #fff3e0;
        padding: 1rem;
        border-radius: 8px;
        border-left: 4px solid #ff9800;
        font-size: 0.9rem;
    }
    
    /* Footer styling */
    .footer {
        text-align: center;
        color: #666;
        font-size: 0.8rem;
        padding: 2rem 0;
        border-top: 1px solid #e0e0e0;
        margin-top: 3rem;
    }
    
    /* Hide Streamlit branding */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
</style>
""", unsafe_allow_html=True)

# ---------------- HEADER ----------------
st.title("🌱 GreenLaw")
st.caption("AI-Powered Environmental Law Enforcement Assistant")

st.markdown("""
GreenLaw helps citizens convert **observed environmental violations**
into **legally actionable complaints** using verified Indian environmental laws.
""")

# Platform badges
col1, col2, col3 = st.columns(3)
with col1:
    st.metric("🔒", "Privacy-First", "No data stored")
with col2:
    st.metric("📚", "Real Laws", "Official sources")
with col3:
    st.metric("🤖", "AI-Assisted", "Human-verified")

st.divider()

# ---------------- DISCLAIMER ----------------
with st.expander("⚠️ Important: Legal & AI Disclaimer", expanded=True):
    st.markdown("""
    <div class="disclaimer-box">
    <strong>Please read before using:</strong>
    <ul>
        <li>This system <strong>does not provide legal advice</strong></li>
        <li>All outputs are <strong>AI-generated drafts</strong> based on retrieved legal text</li>
        <li>Generated documents are <strong>starting points only</strong> — verify before submission</li>
        <li>No personal data is stored or transmitted to third parties</li>
        <li>The AI retrieves text from official Indian environmental laws only</li>
    </ul>
    </div>
    """, unsafe_allow_html=True)

# Additional security warning
st.warning(
    "⚡ **Important**: This tool assists with drafting complaints only. "
    "Final submission and verification must be done by the user. "
    "Do not include personal accusations or unverified claims."
)

# ---------------- INPUT SECTION ----------------
st.subheader("📝 Describe the Environmental Violation")

st.markdown("""
Provide a clear, factual description of the environmental violation you witnessed.
Include details like location, time, and type of pollution.
""")

description = st.text_area(
    label="Incident Description",
    placeholder=(
        "Example: Black smoke is continuously released from a factory chimney "
        "near a residential area. This has been happening daily for the past week, "
        "particularly during early morning hours. The smoke has a strong chemical smell "
        "and is affecting the health of nearby residents."
    ),
    height=150,
    help="Minimum 30 characters required for analysis"
)

# Character count indicator
char_count = len(description.strip()) if description else 0
if char_count > 0:
    if char_count < 30:
        st.warning(f"⚠️ {char_count}/30 characters (minimum 30 required)")
    else:
        st.success(f"✅ {char_count} characters")

# ---------------- VALIDATION ----------------
def is_valid_input(text: str) -> bool:
    """Validate input meets minimum requirements."""
    return text is not None and len(text.strip()) >= 30

# ---------------- ACTION ----------------
st.divider()

if st.button("🔍 Generate Legal Complaint", type="primary", use_container_width=True):
    if not is_valid_input(description):
        st.error("❌ Please provide a detailed description (minimum 30 characters).")
    else:
        with st.spinner("🔄 Analyzing incident and retrieving applicable laws..."):
            try:
                response = requests.post(
                    API_URL,
                    json={"description": description},
                    timeout=30
                )

                if response.status_code != 200:
                    st.error(f"❌ Backend error (Status: {response.status_code}). Please try again later.")
                else:
                    data = response.json()

                    # ---------------- SUCCESS OUTPUT ----------------
                    st.success("✅ Legal complaint generated successfully!")
                    
                    st.divider()

                    # Violation Type
                    st.subheader("🏷️ Detected Violation Type")
                    violation_display = data["violation_type"].replace("_", " ").title()
                    st.info(f"**{violation_display}**")

                    # Cited Laws
                    st.subheader("📜 Cited Legal Provisions")
                    st.markdown("*The following laws were retrieved from official Indian legislation:*")
                    
                    for i, law in enumerate(data["cited_laws"], 1):
                        with st.container():
                            st.markdown(f"""
                            <div class="law-citation">
                                <strong>Citation {i}:</strong><br>
                                {law}
                            </div>
                            """, unsafe_allow_html=True)

                    # Draft Complaint
                    st.subheader("📄 Draft Legal Complaint")
                    st.markdown("*Review and modify this draft before submission:*")
                    
                    complaint_text = st.text_area(
                        label="Generated Complaint",
                        value=data["complaint_text"],
                        height=350,
                        label_visibility="collapsed"
                    )
                    
                    # Download button
                    st.download_button(
                        label="📥 Download Complaint as Text",
                        data=complaint_text,
                        file_name="greenlaw_complaint.txt",
                        mime="text/plain",
                        use_container_width=True
                    )

                    # Confidence Note
                    st.divider()
                    st.subheader("🔍 AI Transparency Note")
                    st.info(f"ℹ️ {data['confidence_note']}")
                    
                    # Next Steps
                    st.subheader("📋 Next Steps")
                    st.markdown("""
                    1. **Review** the generated complaint for accuracy
                    2. **Add** your personal details (name, address, contact)
                    3. **Attach** any photographic evidence you have
                    4. **Submit** to your local Pollution Control Board or Municipal Authority
                    5. **Keep** a copy for your records with date of submission
                    """)

            except requests.exceptions.ConnectionError:
                st.error("❌ Unable to connect to backend service. Please ensure the API is running.")
            except requests.exceptions.Timeout:
                st.error("❌ Request timed out. Please try again.")
            except requests.exceptions.RequestException as e:
                st.error(f"❌ Network error: {str(e)}")
            except Exception as e:
                st.error(f"❌ Unexpected error: {str(e)}")

# ---------------- SIDEBAR ----------------
with st.sidebar:
    st.header("About GreenLaw")
    st.markdown("""
    **GreenLaw** is a civic-tech platform that empowers citizens 
    to take legal action against environmental violations.
    
    ### Supported Violations:
    - 🔥 Garbage Burning
    - 💨 Air Pollution
    - 💧 Water Pollution
    - ♻️ General Environmental
    
    ### Legal Database:
    - Solid Waste Management Rules, 2016
    - Air Act, 1981
    - Water Act, 1974
    - Environment Protection Act, 1986
    
    ---
    
    **SDG Alignment:**
    - SDG 16: Peace, Justice & Strong Institutions
    - SDG 11: Sustainable Cities
    - SDG 13: Climate Action
    """)
    
    st.divider()
    st.caption("Version 1.0.0 | Built for 1M1B AI Internship")

# ---------------- FOOTER ----------------
st.markdown("""
<div class="footer">
    <p><strong>GreenLaw</strong> — AI for Environmental Justice</p>
    <p>Built with responsible AI principles | No legal advice provided</p>
    <p>© 2026 | Created for 1M1B AI for Sustainability Internship</p>
</div>
""", unsafe_allow_html=True)
