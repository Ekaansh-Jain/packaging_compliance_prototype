import os
import json
from PIL import Image
from google import genai
from google.genai import types
from dotenv import load_dotenv
from schemas import ComplianceResult

# --- ADD THIS LINE FIRST ---
load_dotenv() 

# Now the client can successfully find your key
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))
MODEL_NAME = "gemini-3-flash-preview"

def analyze_package_vision(image_path: str) -> ComplianceResult:
    with open("prompts/packaging.txt", "r") as f:
        system_instruction = f.read()

    try:
        img = Image.open(image_path)
    except Exception as e:
        raise ValueError(f"Could not open image at {image_path}: {e}")

    response = client.models.generate_content(
        model=MODEL_NAME,
        contents=["Audit this food packaging image for FSSAI compliance.", img],
        config=types.GenerateContentConfig(
            system_instruction=system_instruction,
            temperature=0.1,
            response_mime_type="application/json",
            response_json_schema=ComplianceResult.model_json_schema(),
        )
    )

    if not response.text:
        raise RuntimeError("No response from model. Check safety filters.")

    raw_json = response.text.strip()
    if raw_json.startswith("```"):
        raw_json = raw_json.replace("```json", "").replace("```", "").strip()

    return ComplianceResult.model_validate_json(raw_json)