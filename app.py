import streamlit as st
import pandas as pd
import random

st.set_page_config(page_title="Intelli-Credit", layout="wide")

# Title
st.title("Intelli-Credit Prototype")

# Section 1: Data Ingestor
st.header("📂 Data Ingestor")
uploaded_file = st.file_uploader("Upload Financial Document (PDF)", type=["pdf"])

if uploaded_file:
    st.success("✅ File uploaded successfully!")

    # Demo structured data table (replace with OCR/ML later)
    data = {
        "Field": ["Turnover", "Debt", "Litigation"],
        "Value": ["12 Cr", "5 Cr", "Yes"]
    }
    st.subheader("Extracted Data")
    st.table(pd.DataFrame(data))

    # Section 2: Research Agent
    st.header("🔎 Research Agent")
    notes = st.text_area("Officer Notes", "Type your notes here...")
    
    # Risk prediction only after upload
    score = random.randint(40, 80)  # demo score
    st.metric("Risk Score", score, delta=-5)

    # Section 3: Recommendation Engine
    st.header("⚖️ Recommendation Engine")
    if score > 60:
        decision = "✅ Approved"
    else:
        decision = "❌ Rejected due to litigation risk"
    st.write(f"Decision: {decision}")

    # Section 4: CAM Report
    cam_report = f"""
    Credit Appraisal Memo
    ---------------------
    Risk Score: {score}
    Decision: {decision}
    Officer Notes: {notes}
    Extracted Data:
    Turnover: 12 Cr
    Debt: 5 Cr
    Litigation: Yes
    """
    st.download_button("📥 Download CAM Report", cam_report)
else:
    st.info("Please upload a PDF file to start risk prediction.")
