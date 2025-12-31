from fastapi import FastAPI
import socket

app = FastAPI()

@app.get("/")
def read_root():
    return {
        "module": "Inventaire des Artefacts", 
        "status": "Running",
        "pod_name": socket.gethostname()
    }

@app.get("/health")
def health():
    return {"status": "ok"}

@app.get("/artefacts")
def get_artefacts():
    return [
        {"id": 1, "name": "Vase en céramique", "period": "Punique"},
        {"id": 2, "name": "Statue de marbre", "period": "Romaine"}
    ]
