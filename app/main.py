from fastapi import FastAPI

app = FastAPI(
    title="Product Subsequence Recommender API",
    description="An API to recommend products based on subsequence matching.",
    docs_url="/",
    redoc_url=None,
)


@app.get("/health", tags=["health"])
def health_check():
    return {"status": "ok"}
