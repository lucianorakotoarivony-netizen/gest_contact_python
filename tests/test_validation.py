
from typing import Iterator
from validator import Validator
from validation import Validation
from menu import Menu
import pytest

class TestValidation:
    @pytest.fixture
    def validation(self) -> Validation:
        return Validation(validator=Validator(),menu=Menu())
    def test_number_valid_first_try(self,validation:Validation) -> None:
        result: str=validation.number_valid("123")
        assert result=="123"
    def test_number_valid_letter_then_number(self, validation:Validation,monkeypatch:pytest.MonkeyPatch) -> None:
        monkeypatch.setattr('builtins.input', lambda _: "456")
        result: str=validation.number_valid("a")
        assert result=="456"
    def test_number_valid_several_attempt(self, validation:Validation,monkeypatch:pytest.MonkeyPatch) -> None:
        inputs: list[str]=["abc","12.5","789"]
        inputs_iter: Iterator[str]=iter(inputs)
        monkeypatch.setattr('builtins.input', lambda _: next(inputs_iter))
        result: str=validation.number_valid("xyz")
        assert result=="789"
    def test_valid_len_phone(self, validation:Validation,monkeypatch:pytest.MonkeyPatch) -> None:
        inputs:list[str]=["abc","123456","xyz","0123456789"]
        inputs_iter: Iterator[str]=iter(inputs)
        monkeypatch.setattr('builtins.input', lambda _:next(inputs_iter))
        result: str=validation.valid_len_phone("123")
        assert result=="0123456789"
    def test_menu_choice(self,validation:Validation,monkeypatch:pytest.MonkeyPatch) -> None:
        inputs: list[str]=["a","b",str(len(validation.menu.list_menu)+1),"1"]
        inputs_iter: Iterator[str]=iter(inputs)
        monkeypatch.setattr('builtins.input',lambda _ :next(inputs_iter))
        result: str=validation.is_between_valid_menu_choice(validation.number_valid("c"))
        assert result=="1"
    def test_is_between_valid_id_choice(self, validation:Validation, monkeypatch:pytest.MonkeyPatch) -> None:
        set_id: set[int]={2,4,6,8,10,12}
        inputs: list[str]=["a","1","id","12"]
        inputs_iter: Iterator[str]=iter(inputs)
        monkeypatch.setattr('builtins.input', lambda _ : next(inputs_iter))
        result:int=validation.is_between_valid_id_choice(validation.number_valid("3"),set_id)
        assert result==12