
from command import AddContactCommand, DeleteContactCommand, GetIdValid, HasContact, ShowContactCommand,EditContactCommand, DeleteAllContact
from repositories.contactrepository import ContactRepository
from contact import Contact
from validator import Validator
from validation import Validation
from factory import CommandFactory
class ContactService:
    def __init__(self, repo:ContactRepository,validation:Validation,validator:Validator,factory:CommandFactory) -> None:
        self.repo: ContactRepository=repo
        self.validation: Validation=validation
        self.validator: Validator=validator
        self.factory: CommandFactory=factory
    def create_contact(self,name:str,phone:str) -> Contact:
        current_contact: Contact=Contact.create_new_contact_with_name(name,phone)
        return current_contact
    def add_contact_into_database(self,current_contact:Contact) -> None:
        name: str=current_contact.name
        phone: str=current_contact.phone
        cmd: AddContactCommand=self.factory.make_add_contact(name,phone)
        cmd.execute()
    def has_contact(self) -> bool:
        cmd: HasContact=self.factory.make_has_contact()
        return cmd.execute()
    def get_id(self)  -> set[int]:
        cmd: GetIdValid =self.factory.make_get_id_contact()
        return cmd.execute()
    def show_contact_in_database(self) -> None:
        cmd: ShowContactCommand=self.factory.make_show_contact()
        cmd.execute()
    def delete_contact_from_database(self,id:int) -> None:
        cmd: DeleteContactCommand=self.factory.make_delete_contact(id)
        cmd.execute()
    def edit_name_contact_in_database_by_id(self,id:int,name:str) -> None:    
        cmd:EditContactCommand=self.factory.make_edit_contact(id,name)
        cmd.execute()
    def delete_all_contact_in_database(self) -> None:
        cmd: DeleteAllContact=self.factory.make_delete_all_contact()
        cmd.execute()