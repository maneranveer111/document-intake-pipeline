from fastapi import FastAPI

app = FastAPI(title="Document Intake Pipeline")

@app.get("/health")
def health():
    return {"status": "ok"}