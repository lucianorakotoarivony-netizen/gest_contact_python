
import json
from typing import Dict,Any
import logging

logging.basicConfig(level=logging.INFO)
logger: logging.Logger=logging.getLogger(__name__)
class Menu:
    def __init__(self) -> None:
        self.list_menu:list[dict[str,Any]]=self.load_menu()
    def load_menu(self):
        try:
            with open("Menu.json","r",encoding="utf-8") as file:
                return json.load(file)
        except FileNotFoundError as e:
            logger.error(f"Fichier absent : {e}")
            raise FileNotFoundError(f"Erreur: {e}")
    def show_menu(self) -> None:
        try:
            for menu in self.list_menu:
                print(f"{menu["id"]} : {menu["option"]}")
        except Exception as e:
            print(f"Erreur d'affichage menu: {e}")