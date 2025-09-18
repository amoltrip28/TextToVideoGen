# AI-Powered Short Video Generator

This project is a web-based application that generates short videos from text prompts using a text-to-video diffusion model from Hugging Face. It consists of a FastAPI backend to handle video generation and a Streamlit frontend for user interaction.

### Streamlit Interface
![Streamlit Interface](/S2.png)

## Features
- Generate short videos from text prompts using a pre-trained diffusion model.
- FastAPI backend to process video generation requests.
- Streamlit frontend for an intuitive user interface.
- Supports customizable video parameters like frame rate, resolution, and inference steps.

## Project Structure
- `__init__.py`: Marks the directory as a Python package.
- `main.py`: FastAPI backend to handle video generation API requests.
- `video_generator.py`: Contains the logic for generating videos using the Hugging Face DiffusionPipeline.
- `app.py`: Streamlit frontend for user interaction and video display.
- `requirements.txt`: Lists the Python dependencies required for the project.

## Requirements
- Python
- Dependencies listed in `requirements.txt`:
  - fastapi
  - uvicorn
  - diffusers
  - transformers
  - torch
  - moviepy
  - accelerate
  - streamlit
  - requests

## Setup Instructions

1. **Clone the Repository**:
   ```bash
   git clone https://github.com/your-username/your-repo-name.git
   cd your-repo-name
   ```

2. **Create a Virtual Environment**:
   ```bash
   python -m venv venv
   source venv/bin/activate
   ```

3. **Install Dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

4. **Run the FastAPI Backend**:
   ```bash
   uvicorn main:app --host 127.0.0.1 --port 8000
   ```

5. **Run the Streamlit Frontend** (in a separate terminal):
   ```bash
   streamlit run app.py
   ```

6. **Access the Application**:
   - Open your browser and go to `http://localhost:8501` to access the Streamlit interface.
   - Enter a text prompt (e.g., "A man saying hello how are you") and click "Generate Video" to create and view the video.

## Usage
- **Backend (FastAPI)**:
  - The API endpoint `/generate_video/` accepts a `prompt` query parameter and returns a generated video file.
  - Example request: `http://127.0.0.1:8000/generate_video/?prompt=A%20man%20saying%20hello%20how%20are%20you`
- **Frontend (Streamlit)**:
  - Enter a text prompt in the provided text area.
  - Click the "Generate Video" button to create and display the video.
  - Videos are saved temporarily as `video.mp4` in the project directory.

### Terminal Output
![Terminal Output](/S1.png)

## Notes
- The text-to-video model is loaded on the CPU by default (`video_generator.py`). For faster performance, modify `video_generator.py` to use a GPU (change `.to("cpu")` to `.to("cuda")`) if you have a compatible GPU and CUDA installed.
- Ensure sufficient memory and computational resources, as video generation can be resource-intensive.
- The generated videos are saved in the `output/videos` directory.

## Troubleshooting
- **Model Loading Issues**: Ensure all dependencies (`diffusers`, `torch`, etc.) are correctly installed and compatible.
- **API Errors**: Verify that the FastAPI server is running before launching the Streamlit app.
- **Video Generation Fails**: Check the prompt format and ensure the model supports it. Adjust parameters like `steps`, `frames`, `height`, or `width` in `video_generator.py` if needed.

## Contributing
Contributions are welcome! Please open an issue or submit a pull request for any improvements or bug fixes.