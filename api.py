from main import load_incidents, analyze_incidents
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, StrictInt
from typing import Literal
app=FastAPI()

class Incident(BaseModel):
    id: StrictInt
    priority: Literal["High", "Medium", "Low"]
    status: Literal["Open", "Closed"]

# python decorator
@app.get("/health")
def health_check():
    return {"status":"healthy"}

@app.get("/welcome")
def welcome():
    return {"message": "Welcome to Incident Analyzer API", "version": "1.0"}

@app.get("/summary")
def summary():
    incidents = load_incidents("incidents.json")
    analysis=analyze_incidents(incidents)
    return analysis

@app.post("/analyze")
def analyze(incidents: list[Incident]):
    if not incidents:
        raise HTTPException(status_code=400, detail="Incident list cannot be empty")
    incident_dicts=[
        incident.model_dump() for incident in incidents
    ]

    return analyze_incidents(incident_dicts)

# POST endpoint not need json.load() ?
# Because FastAPI automatically converts the JSON sent by the client into Python objects.
# FastAPI automatically parses and validates incoming JSON request bodies using the declared parameter type, so we don't need to call json.load() manually.
