
from fastapi import FastAPI, UploadFile, File
from pydantic import BaseModel
import uvicorn
import os

app = FastAPI()

class ResearchQuery(BaseModel):
    keyword: str
    max_results: int

@app.post("/upload-dataset/")
async def upload_dataset(file: UploadFile = File(...)):
    file_location = f"datasets/{file.filename}"
    with open(file_location, "wb+") as file_object:
        file_object.write(await file.read())
    return {"info": f"file '{file.filename}' saved at '{file_location}'"}

@app.post("/query-research/")
async def query_research(data: ResearchQuery):
    return {"result": f"Simulated response for keyword: {data.keyword}, max: {data.max_results}"}

if __name__ == "__main__":
    uvicorn.run("app:app", host="0.0.0.0", port=8000, reload=True)
