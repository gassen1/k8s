from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def read_root():
    return {"module": "Gestion des Fouilles", "status": "Running", "version": "1.0.0"}

@app.get("/health")
def health():
    return {"status": "ok"}

@app.get("/fouilles")
def get_fouilles():
    return [
        {"id": 1, "site": "Carthage", "team": "Equipe A", "status": "En cours"},
        {"id": 2, "site": "Dougga", "team": "Equipe B", "status": "Planifiée"}
    ]
