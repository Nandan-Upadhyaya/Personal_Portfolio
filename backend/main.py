from fastapi import FastAPI

app = FastAPI(
    title="Project Ascend API",
    description="Backend services for my personal career ecosystem.",
    version="0.1.0"
)


@app.get("/")
def root():
    return {"message": "Welcome to Project Ascend API"}


@app.get("/health")
def health_check():
    return {"status": "healthy"}