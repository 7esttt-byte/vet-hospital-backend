from fastapi import FastAPI

app = FastAPI(title="Vet Hospital API", version="1.0.0")

@app.get("/")
def read_root():
    return {"message": "Veterinary Hospital API", "version": "1.0.0"}

@app.get("/health")
def health_check():
    return {"status": "healthy"}
