from fastapi import FastAPI, HTTPException
from fastapi.responses import JSONResponse

from schemas import Patient
from utility import load_data, save_data

app = FastAPI()

@app.get("/patients/{patient_id}")
def get_patient_details(patient_id : str):
    
    data = load_data()
    
    if patient_id in data:
        return data[patient_id]
    
    raise HTTPException(status_code=404, detail="Patient doesn't exist")


@app.post("/patients")
def create_patient(patient : Patient):
    
    data = load_data()
    
    patient_id = str(patient.id)
    
    if patient_id in data:
        raise HTTPException(status_code=409, detail="Patient already exists")
    
    data[str(patient_id)] = patient.model_dump()
    
    save_data(data)
    
    return JSONResponse(status_code=201, content={'message': 'Patient created successfully'})