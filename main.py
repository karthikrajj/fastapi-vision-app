import os
from fastapi import FastAPI, File, UploadFile, HTTPException
from fastapi.responses import HTMLResponse
from google.cloud import vision

os.environ['GOOGLE_APPLICATION_CREDENTIALS'] = 'credentials.json'


app = FastAPI()


vision_client = vision.ImageAnnotatorClient()

@app.get("/", response_class=HTMLResponse)
async def read_root():
    
    with open("index.html") as f:
        return HTMLResponse(content=f.read(), status_code=200)

@app.post("/predict")
async def predict_image(file: UploadFile = File(...)):
    try:
        
        content = await file.read()
        image = vision.Image(content=content)

        
        response = vision_client.label_detection(image=image)
        labels = response.label_annotations

        
        formatted_labels = [f"{label.description} (Confidence: {label.score:.2f})" for label in labels]

        if response.error.message:
            raise HTTPException(status_code=400, detail=f"Vision API Error: {response.error.message}")

        
        return {"labels": formatted_labels}

    except Exception as e:
        raise HTTPException(status_code=500, detail=f"An error occurred: {str(e)}")