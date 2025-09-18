from fastapi import FastAPI
from fastapi.responses import FileResponse
from video_generator import generate_video
import os

app = FastAPI()

@app.get("/generate_video/")
def generate(prompt: str):
    os.makedirs("output/videos", exist_ok=True)
    output_path = generate_video(prompt)
    return FileResponse(output_path, media_type="video/mp4")
