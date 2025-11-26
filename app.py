import csv
from io import StringIO

from fastapi import FastAPI, File, UploadFile

app = FastAPI()

@app.post("/assignWithCsv")
async def assign_soldiers(file: UploadFile = File(...)):
    contents = await file.read()

    csv_data = StringIO(contents.decode("utf-8"))

    reader = csv.DictReader(csv_data)
    data_list = []
    for row in reader:
        data_list.append(row)
    return {"filename": file.filename, "data": data_list}
