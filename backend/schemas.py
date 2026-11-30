from pydantic import BaseModel, Field

class FraseEntrada(BaseModel):
    frase: str = Field(min_length=1, max_length=500)