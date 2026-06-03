from fastapi import FastAPI, File, UploadFile
from fastapi.responses import HTMLResponse
import uvicorn
import numpy as np
from io import BytesIO
from PIL import Image
import tensorflow as tf

app = FastAPI()
MODEL = tf.keras.models.load_model("C:/Users/amosg/3D Objects/Code/New_Model.h5")
CLASS_NAMES = ['Early Blight', "Late Blight", "Healthy"]

# Define medication information
medications = {
    'Early Blight': "Recommended medications: Chlorothalonil, Mancozeb, Copper-based fungicides, Azoxystrobin.",
    'Late Blight': "Recommended medications: Phosphorous acid-based products, Metalaxyl-M (Mefenoxam).",
    'Healthy': "The plant appears to be healthy. No medication is needed."
}

uploaded_image = None  # Store the uploaded image


@app.get("/", response_class=HTMLResponse)
async def get_upload_form():
    return """"
    <!DOCTYPE html>
    <html>
    <head>
        <title>Potato Disease Detection</title>
        <style>
            body {
                font-family: Arial, sans-serif;
                text-align: center;
                background-color: #f5f5f5;
            }
            h1 {
                color: #333;
            }
            form {
                background-color: #fff;
                padding: 20px;
                border-radius: 5px;
                box-shadow: 0 0 10px rgba(0, 0, 0, 0.2);
            }
            input[type="file"] {
                display: none;
            }
            label {
                display: inline-block;
                padding: 10px 20px;
                background-color: #007bff;
                color: #fff;
                cursor: pointer;
            }
            label:hover {
                background-color: #0056b3;
            }
            #prediction {
                font-size: 1.2rem;
                margin-top: 20px;
            }
            #uploaded-image {
                max-width: 300px;
            }
            #medication-info {
                font-size: 1rem;
                margin-top: 20px;
            }
        </style>
        <script>
            function updatePrediction() {
                var fileInput = document.querySelector('input[type="file"]');
                var uploadedImage = document.getElementById("uploaded-image");
                var predictionSpan = document.getElementById("prediction");
                var medicationInfo = document.getElementById("medication-info");

                var formData = new FormData();
                formData.append('file', fileInput.files[0]);

                fetch('/predict', {
                    method: 'POST',
                    body: formData
                })
                .then(response => response.json())
                .then(data => {
                    predictionSpan.textContent = `Prediction: ${data.class} (Confidence: ${data.confidence}%)`;
                    medicationInfo.textContent = data.medication;
                });

                // Display the uploaded image
                uploadedImage.src = URL.createObjectURL(fileInput.files[0]);
            }
        </script>
    </head>
    <body>
        <h1>Potato Disease Detection</h1>
        <h2>Attention upload image of only a single leaf<h2>
        <form action="/predict" method="post" enctype="multipart/form-data">
            <label for="file">Choose an image</label>
            <input type="file" id="file" name="file">
            <input type="button" value="Upload and Predict" onclick="updatePrediction()">
        </form>
        <img id="uploaded-image" src="" alt="Uploaded Image">
        <p id="prediction">Prediction: None</p>
        <p id="medication-info"></p>
    </body>
    </html>"""

def read_file_as_image(data) -> np.ndarray:
    image = np.array(Image.open(BytesIO(data)))
    return image


@app.post("/predict")
async def predict(file: UploadFile = File(...)):
    image = read_file_as_image(await file.read())
    img_batch = np.expand_dims(image, 0)
    predictions = MODEL.predict(img_batch)
    predicted_class = CLASS_NAMES[np.argmax(predictions[0])]
    confidence = np.max(predictions[0])

    # Get medication information based on predicted class
    medication = medications.get(predicted_class, "No medication information available.")

    return {
        'class': predicted_class,
        'confidence': float(confidence),
        'medication': medication
    }


if __name__ == "__main__":
    uvicorn.run(app, host='localhost', port=8000)

