from __future__ import annotations
from dataclasses import dataclass
@dataclass
class Contact:
    _name:str=""
    _phone:str=""
    @property
    def name(self) -> str:
        return self._name
    @name.setter
    def name(self,value:str) -> None:
        self._name=value
    @property
    def phone(self) -> str:
        return self._phone
    @phone.setter
    def phone(self,value:str) -> None:
        self._phone=value
    @classmethod
    def create_new_contact_with_name(cls, name:str,phone:str) -> Contact:
        return cls(name,phone)