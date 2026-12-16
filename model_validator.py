from pydantic import BaseModel, EmailStr, AnyUrl, Field, model_validator
from typing import List, Dict, Optional, Annotated

## Define Schema
class Patient(BaseModel):
    
    name: str
    email: EmailStr
    age: int
    weight: float
    married: bool
    allergies: List[str]
    contact_details: Dict[str, str]
    
    @model_validator(mode = 'after')
    def validate_emergency_contact(cls, model):
        if model.age > 60 and 'emergency' not in model.contact_details:
            raise ValueError('Patients older than 60 must have an emergency contact')
        return model
        
        
def insert_patient_data(patient: Patient):
    print(patient.name)
    print(patient.age)
    print(patient.email)
    print('inserted')
    
patient_info = {'name':'nitish','email': 'abc@icici.com','age': 65, 'weight': 75.2, 'married': True, 'allergies':['pollen','dust'],'contact_details':{'phone':'9181818181', 'emergency': '986573399'}} 

## Object made
patient1 = Patient(**patient_info)

insert_patient_data(patient1)  