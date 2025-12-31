from fastapi import FastAPI
import os

app = FastAPI()

@app.get("/")
def read_root():
    pricing = os.getenv("PRICING_ADULT", "10")
    return {
        "module": "Réservation des Visites", 
        "status": "Running",
        "pricing_adult": f"{pricing} TND"
    }

@app.get("/health")
def health():
    return {"status": "ok"}

@app.get("/reservations")
def get_reservations():
    # Simulation d'accès DB avec Secret
    db_user = os.getenv("DB_USER", "unknown")
    return {
        "reservations": [
            {"id": 1, "visitor": "Hamadi", "site": "Carthage", "date": "2025-01-15"}
        ],
        "connected_to_db_as": db_user
    }
