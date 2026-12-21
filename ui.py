import os
import requests
import streamlit as st

API = os.getenv("API_URL", "https://ai-document-assistant-zulg.onrender.com")
st.title("AI Document Assistant")

file = st.file_uploader("Upload a document", type=["pdf", "txt", "md"])
if file and st.button("Process"):
    r = requests.post(f"{API}/upload", files={"file": (file.name, file.getvalue())}, timeout=300)
    if r.ok:
        st.success("Document ready")
    else:
        st.error(r.text)

question = st.text_input("Ask a question")
if st.button("Ask") and question:
    r = requests.post(f"{API}/ask", json={"question": question}, timeout=120)
    if r.ok:
        data = r.json()
        st.write(data["answer"])
        for s in data["sources"]:
            st.caption(f"{s['file']}, page {s['page']}")
    else:
        st.error(r.text)