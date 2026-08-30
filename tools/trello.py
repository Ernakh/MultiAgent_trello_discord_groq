import os

import requests
from dotenv import load_dotenv


load_dotenv()

API_KEY = os.getenv("TRELLO_API_KEY")
TOKEN = os.getenv("TRELLO_TOKEN")
BOARD_ID = os.getenv("TRELLO_BOARD_ID")
TODO_LIST_ID = os.getenv("TRELLO_TODO_LIST_ID")
DOING_LIST_ID = os.getenv("TRELLO_DOING_LIST_ID")
DONE_LIST_ID = os.getenv("TRELLO_DONE_LIST_ID")

def create_card(title: str, description: str):
    url = "https://api.trello.com/1/cards"

    params = {
        "key": API_KEY,
        "token": TOKEN,
        "idList": TODO_LIST_ID,
        "name": title,
        "desc": description
    }

    response = requests.post(url, params=params)
    response.raise_for_status()

    card = response.json()

    return card

def find_card(title: str):
        """Procura um card pelo título no Trello."""

        url = f"https://api.trello.com/1/boards/{BOARD_ID}/cards"

        params = {
            "key": API_KEY,
            "token": TOKEN
        }

        response = requests.get(url, params=params)
        response.raise_for_status()

        cards = response.json()

        for card in cards:
            if title.lower() in card["name"].lower():
                return {
                    "card_id": card["id"],
                    "title": card["name"]
                }
        return None;



def move_card(card_id: str, status: str):
    """Move um card para DOING ou DONE."""

    lists = {
        "DOING": DOING_LIST_ID,
        "DONE": DONE_LIST_ID
    }

    list_id = lists.get(status.upper())

    if not list_id:
        return "Status inválido."

    url = f"https://api.trello.com/1/cards/{card_id}"

    params = {
        "key": API_KEY,
        "token": TOKEN,
        "idList": list_id
    }

    response = requests.put(url, params=params)
    response.raise_for_status()

    return f"Card movido para {status.upper()}."

def add_comment(card_id: str, comment: str):
    """Adiciona um comentário em um card."""

    url = f"https://api.trello.com/1/cards/{card_id}/actions/comments"

    params = {
        "key": API_KEY,
        "token": TOKEN,
        "text": comment
    }

    response = requests.post(url, params=params)
    response.raise_for_status()

    return "Comentário adicionado."

