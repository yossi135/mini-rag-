from fastapi import FastAPI

app=FastAPI()


@app.get('/welcome')
def welcome():
    return {'message':'hello world'}


# uvicorn main:app --reload --host 0.0.0 --port 8000
