import streamlit as st
import requests

st.set_page_config(page_title="AI Video Generator", layout="centered")

st.title("🎬 AI-Powered Short Video Generator")

prompt = st.text_area("Enter your video prompt:", "A man saying hello how are you")

if st.button("Generate Video"):
    with st.spinner("Generating video... Please wait ⏳"):
        response = requests.get("http://127.0.0.1:8000/generate_video/", params={"prompt": prompt})
        if response.status_code == 200:
            with open("video.mp4", "wb") as f:
                f.write(response.content)
            st.video("video.mp4")
        else:
            st.error("Failed to generate video. Try again.")

st.subheader("Generated Videos")