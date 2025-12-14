from __future__ import annotations
from abc import ABC, abstractmethod
from typing import Any,List,Tuple,Optional
from repositories.contactrepository import ContactRepository
class Command(ABC):
    @abstractmethod
    def execute(self) -> Any:
        pass

class AddContactCommand(Command):
    def __init__(self,repo:ContactRepository, name:str, phone:str) -> None:
        self.repo: ContactRepository =repo
        self.name:str=name
        self.phone:str=phone
    def execute(self) -> None:
        self.repo.add_new_contact(self.name,self.phone)

class ShowContactCommand(Command):
    def __init__(self,repo:ContactRepository) -> None:
        self.repo: ContactRepository=repo
    def execute(self) -> None:
        self.repo.show_contact()

class DeleteContactCommand(Command):
    def __init__(self,repo:ContactRepository, id:int) -> None:
        self.repo: ContactRepository=repo
        self.id: int=id
    def execute(self) -> None:
        self.repo.delete_contact_by_id(self.id)

class GetIdValid(Command):
    def __init__(self, repo:ContactRepository) -> None:
        self.repo: ContactRepository=repo
    def execute(self) -> Optional[set[int]]:
        return self.repo.get_id_contact()
    
class EditContactCommand(Command):
    def __init__(self, repo:ContactRepository,id:int,name:str) -> None:
        self.repo: ContactRepository=repo
        self.name: str=name
        self.id: int=id
    def execute(self) -> None:
        self.repo.edit_contact_name_by_id(self.id,self.name)

class DeleteAllContact(Command):
    def __init__(self, repo:ContactRepository) -> None:
        self.repo: ContactRepository=repo
    def execute(self) -> None:
        self.repo.delete_all_contact()

class HasContact(Command):
    def __init__(self,repo:ContactRepository) -> None:
        self.repo: ContactRepository=repo
    def execute(self)  -> bool:
        return self.repo.has_contact()
    
class FindAll(Command):
    def __init__(self,repo:ContactRepository) -> None:
        self.repo: ContactRepository=repo
    def execute(self) -> Any:
        return self.repo.find_all()