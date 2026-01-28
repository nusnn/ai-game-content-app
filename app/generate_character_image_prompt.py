from app.generate_character import load_prompt

def generate_image_prompt(data: dict):
    prompt = load_prompt(
        "prompts/character_image_prompt.txt",
        data
    )
    return prompt

if __name__ == "__main__":
    input_data = {
        "character_name": "Aelwyn",
        "character_role": "Mage",
        "visual_traits": "silver hair, glowing blue eyes, arcane robe",
        "art_style": "stylized fantasy, mobile game art",
        "mood": "calm and mysterious",
        "camera": "half-body portrait",
        "background": "soft magical background",
        "quality": "high detail"
    }

    print(generate_image_prompt(input_data))
