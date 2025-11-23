import requests
import os

api_url = "https://api-inference.huggingface.co/models/distilbert-base-uncased-finetuned-sst-2-english"
headers = {
    "Authorization": f"Bearer {os.environ.get('HUGGINGFACE_TOKEN')}"
}

text = "I love this movie! It was fantastic."

response = requests.post(api_url, headers=headers, json={"inputs": text})

if response.status_code == 200:
    result = response.json()
    print(f"Sentiment: {result[0][0]['label']} with confidence: {result[0][0]['score']:.4f}")
else:
    print(f"Error: {response.status_code} - {response.text}")