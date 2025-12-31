from fastapi import FastAPI
import os
import json

app = FastAPI()
DATA_PATH = "/data/sites.json"

def load_sites():
    if not os.path.exists(DATA_PATH):
        return []
    with open(DATA_PATH, "r") as f:
        return json.load(f)

def save_sites(sites):
    with open(DATA_PATH, "w") as f:
        json.dump(sites, f)

@app.get("/")
def read_root():
    return {"module": "Gestion des Sites", "status": "Running"}

@app.get("/health")
def health():
    return {"status": "ok"}

@app.get("/sites")
def get_sites():
    return load_sites()

@app.post("/sites")
def create_site(name: str, location: str):
    sites = load_sites()
    new_site = {"id": len(sites) + 1, "name": name, "location": location}
    sites.append(new_site)
    save_sites(sites)
    return new_site
