import streamlit as st
from google import genai
import os

st.set_page_config(page_title="DevPulse AI", page_icon="🚀", layout="centered")

st.title("🚀 DevPulse AI")
st.subheader("AI DevOps Incident Resolver & Team Communication Co-Pilot")
st.write("Turn raw server errors, CI/CD logs, or code changes into instant technical fixes and clear stakeholder updates.")

api_key = st.secrets.get("GEMINI_API_KEY") or os.environ.get("GEMINI_API_KEY")

if not api_key:
    st.error("⚠️ GEMINI_API_KEY not found. Please add it in Streamlit Secrets.")
    st.stop()

if api_key.startswith("AQ."):
    client = genai.Client(vertexai=True, api_key=api_key)
else:
    client = genai.Client(api_key=api_key)

mode = st.selectbox(
    "Select Workflow:",
    [
        "Incident / Error Log -> Fix + Slack Status Update",
        "Git Commit / PR Notes -> Release Notes + Client Email",
        "Deployment Architecture -> Pre-Launch Checklist"
    ]
)

raw_input = st.text_area(
    "Paste your logs, error trace, or technical notes:",
    height=170,
    placeholder="e.g., Error: ECONNREFUSED 127.0.0.1:5432 at TCPConnectWrap.afterConnect..."
)

if st.button("⚡ Generate DevOps & Comms Plan", type="primary"):
    if not raw_input.strip():
        st.warning("Please paste some logs or technical notes first.")
    else:
        with st.spinner("Analyzing technical context and drafting team communications..."):
            prompt = f"""
            You are an expert Staff DevOps Engineer and Technical Product Manager.
            Workflow selected: {mode}
            
            Technical Input:
            \"\"\"{raw_input}\"\"\"
            
            Generate a clean, startup-ready output divided into two clear sections:
            
            ### 🛠️ Part 1: Engineering & DevOps Action Plan
            - **Root Cause / Summary:** Concise technical breakdown.
            - **Immediate Fix / Next Steps:** Actionable commands, code fixes, or checklist items.
            - **Severity / Priority:** (Low / Medium / High / Critical)
            
            ### 💬 Part 2: Stakeholder & Team Communication
            - **Slack / Discord Update:** Short, structured message for the engineering channel.
            - **Executive / Client Update:** Clear, jargon-free status update ready to send.
            """
            try:
                response = client.models.generate_content(
                    model="gemini-3.5-flash-lite",
                    contents=prompt,
                )
                st.markdown("---")
                st.markdown(response.text)
            except Exception as e:
                st.error(f"Error generating response: {e}")
