from fastapi import FastAPI


app = FastAPI(title="ci/cd")


@app.get("/")
def home():
    return {"message":"Hello World!"  "Im Working fine with Git    do something here"}