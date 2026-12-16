from fastapi import FastAPI
from pydantic import BaseModel, Field, field_validator, model_validator
from typing import Annotated
import json

app = FastAPI()

## Request Models

class User(BaseModel):
    
    name : Annotated[str, Field(..., description='Enter name of the user')]
    age : Annotated[int, Field(..., description='Enter user age')]
    
    @model_validator(mode = 'after')
    def validate_user(self):
        if self.age < 18:
            raise ValueError('Prediction cannot be made for users with age < 18')
        return self
    
class InputData(BaseModel):
    
    text: Annotated[str, Field(..., min_length=1, max_length=4000, description='Enter text to be analyzed')]
    
    @field_validator('text')
    @classmethod
    def text_validator(cls, value):
        if not value.strip():
            raise ValueError('Text cannot contain only whitespace')
        
        return value
    

class PredictionRequest(BaseModel):
    
    user : User
    input_data: InputData
    
# Response Models 
class PredictionResult(BaseModel):
    prediction : str
    
    confidence : Annotated[float, Field(..., ge=0, le=1)]
    
class PredictionResponse(BaseModel):
    user: User
    prediction_result: PredictionResult
    
## /predict endpoint

@app.post('/predict', response_model=PredictionResponse) 
def predict(data : PredictionRequest):
    
    ## data is already a PredictionRequest model instance, not a dictionary
    name = data.user.name
    age = data.user.age
    text = data.input_data.text        

    return {
        'user':{
            'name': name,
            'age': age
        },
        'prediction_result':{
            'prediction': 'Positive',
            'confidence': 0.92
        }
    }