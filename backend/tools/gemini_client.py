import os
import json
from google import genai
from google.genai import types
from typing import Type
from pydantic import BaseModel

# Initialize Gemini Client lazily
_client = None

def get_client() -> genai.Client:
    global _client
    if _client is None:
        API_KEY = os.getenv("GEMINI_API_KEY")
        _client = genai.Client(api_key=API_KEY) if API_KEY else genai.Client()
    return _client
MODEL_NAME = "gemini-3.1-flash-lite-preview" # Use a valid model string
def generate_structured_response(prompt: str, schema: Type[BaseModel], model_name: str = MODEL_NAME) -> BaseModel:
    """
    Calls Gemini and returns a response matching the given Pydantic schema.
    """
    schema_json = json.dumps(schema.model_json_schema())
    system_instruction = f"You must output your response as a valid JSON object matching this exact schema: {schema_json}"
    
    full_prompt = f"{system_instruction}\n\nUser Query: {prompt}"
    
    response = get_client().models.generate_content(
        model=model_name,
        contents=full_prompt,
        config=types.GenerateContentConfig(
            response_mime_type="application/json"
        )
    )
    
    try:
        data = json.loads(response.text)
        return schema(**data)
    except Exception as e:
        raise Exception(f"Failed to parse Gemini response: {str(e)}\nRaw Response: {response.text}")
