import requests
import json

url = "http://localhost:8000/diagnose"
payload = {
    "color1": "Navy",
    "material1": "Cotton",
    "style1": "Formal",
    "color2": "Black",
    "material2": "Wool",
    "style2": "Formal",
    "occasion": "Wedding"
}

try:
    response = requests.post(url, json=payload)
    print(f"Status: {response.status_code}")
    print(f"Response: {json.dumps(response.json(), indent=2)}")
except Exception as e:
    print(f"Error: {e}")
