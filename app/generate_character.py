import os
import json
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def parse_json(output: str):
    try:
        return json.loads(output)
    except json.JSONDecodeError:
        raise ValueError("AI returned invalid JSON")

def load_prompt(template_path: str, variables: dict) -> str:
    with open(template_path, "r", encoding="utf-8") as f:
        prompt = f.read()

    for key, value in variables.items():
        prompt = prompt.replace(f"{{{{{key}}}}}", value)

    return prompt

def generate_character(data: dict):
    prompt = load_prompt(
        "prompts/character_prompt.txt",
        data
    )

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "user", "content": prompt}
        ],
        temperature=0.7
    )

    # return response.choices[0].message.content
    raw = response.choices[0].message.content
    return parse_json(raw)



if __name__ == "__main__":
    input_data = {
        "game_genre": "Fantasy RPG",
        "character_role": "Mage",
        "personality": "Calm, intelligent, mysterious",
        "target_audience": "Casual mobile gamers",
        "tone": "Epic but friendly",
        "output_language": "English"
    }

    result = generate_character(input_data)
    print(result)
