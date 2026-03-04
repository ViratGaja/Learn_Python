from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware


app=FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
   allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/get-article")
def send_data():
    return{
        "title":"Hey FastApi ",
        "para":"This is paragraph for FastApi"
    }
    
    