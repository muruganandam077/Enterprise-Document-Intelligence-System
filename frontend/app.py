import streamlit as st
import requests
import os

API_URL = os.getenv("API_URL", "http://localhost:8000/api/v1")

st.set_page_config(page_title="Enterprise Document Intelligence", layout="wide")

st.title("Enterprise Document Intelligence System")

# Sidebar for Setup
with st.sidebar:
    st.header("Document Ingestion")
    uploaded_file = st.file_uploader("Upload PDF", type=['pdf'])
    if uploaded_file is not None:
        if st.button("Ingest Document"):
            with st.spinner("Processing..."):
                files = {"file": (uploaded_file.name, uploaded_file, "application/pdf")}
                try:
                    # Note: interacting with 'backend' service name
                    response = requests.post(f"{API_URL}/ingest", files=files) 
                    if response.status_code == 200:
                        st.success(f"Ingested! {response.json()}")
                    else:
                        st.error(f"Error: {response.text}")
                except Exception as e:
                    st.error(f"Connection error: {e}")

# Main Area
tab1, tab2 = st.tabs(["QA & Retrieval", "What-If Simulation"])

with tab1:
    st.header("Ask Questions")
    question = st.text_input("Enter your question about the document:")
    if st.button("Ask"):
        if question:
            with st.spinner("Thinking..."):
                try:
                    response = requests.post(f"{API_URL}/query", json={"question": question})
                    if response.status_code == 200:
                        data = response.json()
                        st.markdown(f"**Answer:** {data['answer']}")
                        st.subheader("Source Context")
                        for idx, source in enumerate(data['context']):
                            with st.expander(f"Reference {idx+1} (Score: {source['score']:.2f})"):
                                st.write(source['text'])
                    else:
                        st.error(f"Error: {response.text}")
                except Exception as e:
                    st.error(f"Connection error: {e}")

with tab2:
    st.header("Decision Simulation")
    scenario = st.text_area("Describe a 'What-if' scenario:")
    if st.button("Simulate"):
        if scenario:
            with st.spinner("Analyzing..."):
                try:
                    response = requests.post(f"{API_URL}/simulate", json={"scenario": scenario})
                    if response.status_code == 200:
                        data = response.json()
                        st.json(data)
                    else:
                        st.error(f"Error: {response.text}")
                except Exception as e:
                    st.error(f"Connection error: {e}")
