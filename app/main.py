from fastapi import FastAPI, HTTPException
from app.schemas import (
    CharacterRequest,
    CharacterResponse,
    CharacterImagePromptRequest
)
from app.generate_character import generate_character
from app.generate_character_image_prompt import generate_image_prompt
from app.generate_image import generate_image
from fastapi.staticfiles import StaticFiles

app = FastAPI(
    title="AI Game Content Generator",
    description="Generate game characters and image prompts using AI",
    version="1.0.0"
)

app.mount("/images", StaticFiles(directory="images"), name="images")

@app.post("/generate-character", response_model=CharacterResponse)
def create_character(request: CharacterRequest):
    try:
        result = generate_character(request.dict())
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/generate-character-image-prompt")
def create_image_prompt(request: CharacterImagePromptRequest):
    try:
        prompt = generate_image_prompt(request.dict())
        return {"image_prompt": prompt}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/generate-character-image")
def create_character_image(request: CharacterImagePromptRequest):
    try:
        image_prompt = generate_image_prompt(request.dict())
        image_url = generate_image(image_prompt)

        return {
            "image_prompt": image_prompt,
            "image_url": image_url
        }

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
