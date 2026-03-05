import os

import requests
from dotenv import load_dotenv

url = "https://lucas-dlb-oc-p5-ml-api.hf.space/predict"

load_dotenv()

headers = {
    "Authorization": f"Bearer {os.environ["HGF_API_TOKEN"]}",  # ton HF_TOKEN
    "Content-Type": "application/json",
}

data = {
    "heure_supplementaires": 0
}

r = requests.post(
    "https://lucas-dlb-oc-p5-ml-api.hf.space/predict",
    json=data,
    headers=headers,
)

print(r.json())