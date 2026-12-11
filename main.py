from fastapi import FastAPI

#creates the application
app = FastAPI()

#specify one get route
@app.get("/health")
def health():
    return {"status": "ok"}

