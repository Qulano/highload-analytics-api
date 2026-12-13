from pydantic import BaseModel, Field, field_validator

class OrderCreateSchema(BaseModel):
    item: str = Field(min_length=2, max_length=100)
    price: int = Field(gt=0)
    client_id: int = Field(gt=0)
    discount: int = Field(default=0, ge=0)
    
class ClientCreateSchema(BaseModel):
    name: str = Field(min_length=2, max_length=25)
    age: int = Field(gt=0, lt=120)
    email: str = Field(min_length=5, max_length=254)
    
    @field_validator("name")
    @classmethod
    def check_only_letters(cls, value: str) -> str:
        value = value.strip()
        if not value.replace(" ","").isalpha():
            raise ValueError("Строка должна содержать только буквы")
        return value