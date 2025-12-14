class Validator:
    def is_number(self,value:str) -> bool:
        return value.isdigit()
    def is_between(self,value:str, min:int, max:int) -> bool:
        return min <= int(value) <= max
    def need_equality(self,value:str, reference:int) -> bool:
        return len(value)==reference
