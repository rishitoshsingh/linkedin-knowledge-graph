import os

import requests
from dotenv import load_dotenv

load_dotenv()

url = "https://emsiservices.com/skills/versions/latest/extract"

querystring = {"language":"en"}

def extract_skills(text: str, confidenceThreshold: float = 0.6):
    payload = {
        "text": text,
        "confidenceThreshold": confidenceThreshold
    }
    headers = {
        "Authorization": f"Bearer {os.getenv('lightcast_secret')}",
        "Content-Type": "application/json"
    }
    response = requests.request("POST", url, json=payload, headers=headers, params=querystring)
    print(response.text)
    skills = [ {"id": skill["id"], "name": skill["name"]} for skill in response.json().get("data", []) ]
    return skills



if __name__ == "__main__":
    text = "... Great candidates also have\n\n Experience with a particular JS MV* framework (we happen to use React)\n Experience working with databases\n Experience with AWS\n Familiarity with microservice architecture\n Familiarity with modern CSS practices, e.g. LESS, SASS, CSS-in-JS ..."
    skills = extract_skills(text)
    print(skills)
    skills = extract_skills(text)
    print(skills)
