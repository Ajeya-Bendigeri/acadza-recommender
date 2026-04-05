from fastapi import FastAPI
from app.routes import analyze, recommend, question, leaderboard

app = FastAPI(title="Acadza Recommender System")


@app.get("/")
def root():
    return {"message": "Acadza Recommender API is running"}

app.include_router(analyze.router)
app.include_router(recommend.router)
app.include_router(question.router)
app.include_router(leaderboard.router)