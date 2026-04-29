from pydantic import BaseModel, Field

class Api(BaseModel):
    numero: str = Field(min_length=13, max_length=19)
    valid: str = Field(min_length=5, max_length=5)
    cvv: str = Field(min_length=3, max_length=4)
    titular: str = Field(min_length=3, max_length=100)
