
from contact import Contact
from factory import CommandFactory
from validator import Validator
from validation import Validation
from menu import Menu
from service.contactservice import ContactService
import logging
logging.basicConfig(level=logging.INFO)
logger : logging.Logger=logging.getLogger(__name__)
    
class UI:
    def __init__(self,factory:CommandFactory,contact_service:ContactService,validator:Validator,validation:Validation,menu:Menu) -> None:
        self.menu: Menu=menu
        self.factory: CommandFactory=factory
        self.contact_service: ContactService=contact_service
        self.validation: Validation=validation
        self.validator: Validator=validator
    def choose_action(self) -> str:
        choice:str=self.validation.is_between_valid_menu_choice(self.validation.number_valid(input("Que voulez vous faire ? : ")))
        return choice
    def add_contact(self) -> None:
        """Ajoute un contact à la base de donnée."""
        name:str=input("Saisir le nom de votre contact : ")
        phone:str=self.validation.valid_len_phone(self.validation.number_valid(input("Saisir le numéro de téléphone à 10 chiffres: ")))
        current_contact: Contact=self.contact_service.create_contact(name,phone)
        try:
            self.contact_service.add_contact_into_database(current_contact)
        except Exception as e:
            logger.error(f"Erreur : {e}")
    def show_contact(self)  -> None:
        """Affiche les contacts."""
        if self.contact_service.has_contact():
            self.contact_service.show_contact_in_database()
        else:
            print("Vous n'avez aucun contact actuellement")
    def delete_contact(self) -> None:
        """Supprime un contact en utilisant son id."""
        if not self.contact_service.has_contact():
            print("Vous n'avez actuellement aucun contact : ")
        else:
            self.show_contact()
            id_valid: set[int]=self.contact_service.get_id()
            id:int=self.validation.is_between_valid_id_choice(self.validation.number_valid(input("Saisir l'id du contact à supprimer.")),id_valid)
            self.contact_service.delete_contact_from_database(id)
    def edit_contact(self) -> None:
        """Modifie le nom d'un contact."""
        if not self.contact_service.has_contact():
            print("Vous n'avez actuellement aucun contact : ")
        else:
            self.show_contact()
            id_valid:set[int]=self.contact_service.get_id()
            id:int=self.validation.is_between_valid_id_choice(self.validation.number_valid(input("Saisir l'id du contact à modifier.")),id_valid)
            name:str=input("Saisir le nouveau nom : ")
            self.contact_service.edit_name_contact_in_database_by_id(id,name)
    def delete_all_contact(self) -> None:
        """Supprime tous les contacts de la base de donnée."""
        self.contact_service.delete_all_contact_in_database()

    def start(self) -> None:
        while True:
            self.menu.show_menu()
            choice:int=int(self.choose_action())
            match choice:
                case 1:
                    self.add_contact()
                case 2:
                    self.edit_contact()
                case 3:
                    self.delete_contact()
                case 4:
                    self.show_contact()
                case 5:
                    self.delete_all_contact()
                case 6:
                    print("Tchiao")
                    break
