from validator import Validator
from menu import Menu
class Validation:
    def __init__(self,validator:Validator,menu:Menu) -> None:
        self.validator: Validator=validator
        self.menu: Menu=menu
    def number_valid(self,value:str) -> str:
        while not self.validator.is_number(value):
            value=input("Veuillez saisir un chiffre. Recommencer : ")
        return value
    def valid_len_phone(self, phone_number:str) -> str:
        while not self.validator.need_equality(phone_number,10):
            phone_number=self.number_valid(input("Numéro de téléphone invalide, veuillez saisir un numéro de téléphone à 10 chiffres : "))
        return phone_number
    def is_between_valid_menu_choice(self,value:str) -> str:
        while not self.validator.is_between(value,1,len(self.menu.list_menu)):
            value=self.number_valid(input("Saisie invalide. Veuillez recommencer : "))
        return value
    def is_between_valid_id_choice(self,value:str,id_valid:set[int]) -> int:
        while int(value) not in id_valid:
            value=self.number_valid(input("Ce contact n'existe pas. Veuillez en choisir un autre : "))
        return int(value)