from fastapi import FastAPI

# Create the backend application.
app = FastAPI()


@app.get("/health")
def health_check():
    return {"status": "ok"}