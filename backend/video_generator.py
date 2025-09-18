from diffusers import DiffusionPipeline
import torch
from moviepy import ImageSequenceClip
import numpy as np
from transformers.models.esm.openfold_utils import frames_and_literature_positions_to_atom14_pos

# Load HuggingFace text-to-video model
pipe = DiffusionPipeline.from_pretrained(
    "damo-vilab/text-to-video-ms-1.7b", dtype=torch.float16
).to("cpu")

# def generate_video(prompt: str, output_path="output/videos/output.mp4", steps=5, fps=8):
#     result = pipe(prompt, num_inference_steps=steps).frames
# # Depending on pipeline version, frames are in result.frames or result.images
#     if hasattr(result, "frames"):
#         video_frames = result.frames
#     else:
#         video_frames = result["images"]
#
#     # Convert PIL images to numpy arrays
#     frames = [np.array(frame) for frame in video_frames]
#     clip = ImageSequenceClip(frames, fps=fps)
#     clip.write_videofile(output_path, codec="libx264")
#     return output_path

def generate_video(prompt: str, output_path="output/videos/output.mp4", steps=8, fps=8, frames=16, height=256, width=256):
    # Generate frames
    result = pipe(
        prompt,
        num_inference_steps=steps,
        num_frames=frames,
        height=height,
        width=width,
    )

    # Some pipelines return .frames, others .images
    if hasattr(result, "frames"):
        video_frames = result.frames
    elif hasattr(result, "images"):
        video_frames = result.images
    else:
        raise ValueError(f"Unexpected pipeline output type: {type(result)}")

    # Convert to numpy
    frames = [np.array(frame) for frame in video_frames]

    # Save video
    clip = ImageSequenceClip(frames, fps=fps)
    clip.write_videofile(output_path, codec="libx264", audio=False)

    return output_path
