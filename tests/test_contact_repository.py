
import pytest
from database.connection import DatabaseConnection
from repositories.contactrepository import ContactRepository
from typing import Optional,Tuple

class TestContactRepository:
    """Test pour contact repository"""
    @pytest.fixture
    def repo(self):
        with DatabaseConnection() as dbc:
            repo=ContactRepository(dbc)
            repo.setup_database()
            repo.delete_all_contact()
            yield repo
    def test_setup_database(self,repo:ContactRepository) -> None:
        assert True
    def test_has_contact_in_empty_table(self,repo:ContactRepository) -> None:
        result: bool=repo.has_contact()
        assert result==False
    def test_add_contact_and_has_contact(self,repo:ContactRepository) -> None:
        repo.delete_all_contact()
        repo.add_new_contact("KheyroW","0123456789")
        result: bool=repo.has_contact()
        assert result==True
    def test_find_all_in_empty_table(self,repo:ContactRepository) -> None:
        repo.delete_all_contact()
        contact:Optional[Tuple[int,str,str]]=repo.find_all()
        test: int=len(contact)
        assert test==0
    def test_find_all_in_table_with_contact(self,repo:ContactRepository) -> None:
        repo.delete_all_contact()
        repo.add_new_contact("KheyroW","0123456789")
        repo.add_new_contact("Ploum","9876543210")
        contact:Optional[Tuple[int,str,str]]=repo.find_all()
        test: int=len(contact)
        assert test==2
    def test_get_id_in_empty_table(self, repo:ContactRepository) -> None:
        repo.delete_all_contact()
        set_id:Optional[set[int]]=repo.get_id_contact()
        assert set_id==set()
    def test_get_id_in_table_with_contact(self, repo:ContactRepository) -> None:
        repo.delete_all_contact()
        repo.add_new_contact("KheyroW","0123456789")
        repo.add_new_contact("Ploum","9876543210")
        ids:Optional[set[int]]=repo.get_id_contact()
        assert len(ids)==2
    def test_edit_contact_by_id(self,repo:ContactRepository) -> None:
        repo.delete_all_contact()
        repo.add_new_contact("KheyroW","0123456789")
        contact:Tuple[int,str,str]=repo.find_all()[0]
        print(contact)
        id_contact:int=contact[0]
        repo.edit_contact_name_by_id(id_contact,"Ploum")
        contact=repo.find_all()[0]
        name_contact:Optional[str]=contact[1]
        assert name_contact=="Ploum"
    def test_add_new_contact_without_name(self,repo:ContactRepository) -> None:
        repo.delete_all_contact()
        repo.add_new_contact("","0123456789")
        contact:Tuple[int,str,str]=repo.find_all()[0]
        contact_name:str=contact[1]
        assert contact_name=="inconnu(e)"
