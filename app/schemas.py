from pydantic import BaseModel
from typing import List

class CharacterRequest(BaseModel):
    game_genre: str
    character_role: str
    personality: str
    target_audience: str
    tone: str
    output_language: str


class Ability(BaseModel):
    name: str
    description: str


class CharacterResponse(BaseModel):
    character_name: str
    short_description: str
    backstory: str
    abilities: List[Ability]
    personality_traits: List[str]


class CharacterImagePromptRequest(BaseModel):
    character_name: str
    character_role: str
    visual_traits: str
    art_style: str
    mood: str
    camera: str
    background: str
    quality: str
