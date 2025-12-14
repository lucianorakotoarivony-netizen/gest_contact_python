from __future__ import annotations
from repositories.contactrepository import ContactRepository
from typing import Protocol
from command import AddContactCommand, ShowContactCommand, DeleteContactCommand, GetIdValid, EditContactCommand, DeleteAllContact, HasContact, FindAll


class CommandFactory(Protocol):
    def make_add_contact(self, name:str, phone:str) -> AddContactCommand:...
    def make_show_contact(self) -> ShowContactCommand:...
    def make_delete_contact(self,id:int) -> DeleteContactCommand:...
    def make_get_id_contact(self) -> GetIdValid:...
    def make_edit_contact(self) -> EditContactCommand:...
    def make_delete_all_contact(self)-> DeleteAllContact:...
    def make_has_contact(self) -> HasContact:...
    def make_find_all(self)-> FindAll:...

class ConcreteCommandFactory():
    def __init__(self, repo:ContactRepository) -> None:
        self.repo: ContactRepository=repo
    def make_add_contact(self, name:str, phone:str) -> AddContactCommand:
        return AddContactCommand(self.repo, name, phone)
    def make_show_contact(self) -> ShowContactCommand:
        return ShowContactCommand(self.repo)
    def make_delete_contact(self,id:int) -> DeleteContactCommand:
        return DeleteContactCommand(self.repo,id)
    def make_get_id_contact(self) -> GetIdValid:
        return GetIdValid(self.repo)
    def make_edit_contact(self, id:int,name:str) -> EditContactCommand:
        return EditContactCommand(self.repo,id,name)
    def make_delete_all_contact(self)-> DeleteAllContact:
        return DeleteAllContact(self.repo)
    def make_has_contact(self) -> HasContact:
        return HasContact(self.repo)
    def make_find_all(self) -> FindAll:
        return FindAll(self.repo)