from fastapi import FastAPI
from pydantic import BaseModel

app=FastAPI()

class SummaryRequest(BaseModel):
    text:str
    max_points:int

@app.post("/summarize")
def summarize(request:SummaryRequest):
    return{
        "original_length": len(request.text),
        "summary": f"Summary with {request.max_points} points",
        "text_preview": request.text[:50]
    }
