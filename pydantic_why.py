from pydantic import BaseModel, EmailStr, AnyUrl, Field
from typing import List, Dict, Optional, Annotated

## Define Schema
class Patient(BaseModel):
    
    name: Annotated[str, Field(max_length=50, title='Name of the patient', description='Give the name of the patient in less than 50 chars', examples=['Akshat','Amit'])]
    email: EmailStr
    age: int
    weight: Annotated[float, Field(gt=0, strict = True)]
    married: Optional[bool] = None  ## None is default value in optional here
    allergies: Optional[List[str]] = None
    contact_details: Dict[str, str]
        
            
def insert_patient_data(patient: Patient):
    print(patient.name)
    print(patient.age)
    print(patient.email)
    print('inserted')
    
patient_info = {'name':'nitish','email': 'abc@gmail.com','age': 30, 'weight': 75.2, 'married': True, 'allergies':['pollen','dust'],'contact_details':{'phone':'9181818181'}} 

## Object made
patient1 = Patient(**patient_info)

insert_patient_data(patient1)