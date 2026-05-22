from google import genai
from dotenv import load_dotenv
import os

load_dotenv()

my_api_key = os.getenv("GEMINI_API_KEY")

client = genai.Client(api_key = my_api_key)

def content_generator(images):
    promt = """You are a professional structural engineer.
    
    Analyze ONLY the uploaded slab reinforcement drawing.
    
    Extract only clearly visible information.
    
    Return output in these sections:
    
    1. Slab Type
    2. Slab Thickness
    3. Main Reinforcement
    4. Distribution Reinforcement
    5. Bar Spacing
    6. Structural Observations
    7. Possible Design Concerns

    Do not guess dimensions that are not labeled.
    
    If information is unclear, say:
    "Not clearly visible in drawing."""

    response = client.models.generate_content(
        model = "gemini-3-flash-preview",
        contents = [images,promt]
    )
    return response.text
