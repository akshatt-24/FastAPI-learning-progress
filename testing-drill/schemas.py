from pydantic import BaseModel, Field
from typing import Annotated

class Patient(BaseModel):
    id : int
    name : Annotated[str, Field(min_length=2, description= "Enter name of the patient")]
    
    age : Annotated[int, Field(ge=18, description="Enter age of the patient")]
    
    condition : str