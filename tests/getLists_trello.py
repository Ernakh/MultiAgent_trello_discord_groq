import os

import requests
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("TRELLO_API_KEY")
TOKEN = os.getenv("TRELLO_TOKEN")
BOARD_ID = os.getenv("TRELLO_BOARD_ID")

url = f'https://api.trello.com/1/boards/{BOARD_ID}/lists'

params = {
    'key': API_KEY,
    'token': TOKEN
}

response = requests.get(url, params=params)
response.raise_for_status()

lists = response.json()

for list in lists:
    print(f"List Name: {list['name']}, List ID: {list['id']}")