from fastapi import FastAPI

app = FastAPI(
    title="Alert Service"
)


@app.get(
    "/health"
)
def health():

    return {
        "status": "healthy"
    }