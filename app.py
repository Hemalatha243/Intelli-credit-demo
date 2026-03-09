import streamlit as st

st.title("Intelli-Credit Prototype")

st.header("📂 Data Ingestor")
uploaded_file = st.file_uploader("Upload Financial Document (PDF)", type=["pdf"])
if uploaded_file:
    st.success("✅ File uploaded successfully!")

st.header("🔎 Research Agent")
st.metric("Risk Score", 62, delta=-5)

st.header("⚖️ Recommendation Engine")
st.write("Decision: ❌ Rejected due to litigation risk")

st.download_button("📥 Download CAM Report", "This is a sample CAM report content.")
