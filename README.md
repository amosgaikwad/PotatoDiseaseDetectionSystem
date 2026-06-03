# 🥔 Potato Disease Detection System

An AI-powered web application that detects diseases in potato plant leaves using Deep Learning and Computer Vision techniques. The system helps farmers and agricultural researchers identify plant diseases at an early stage, reducing crop loss and improving productivity.

---

## 📌 Project Overview

Potato crops are highly vulnerable to various diseases that can significantly affect yield and quality. Manual disease detection requires expert knowledge and can be time-consuming. This project leverages Deep Learning to automatically classify potato leaf diseases from images.

The system analyzes uploaded leaf images and predicts whether the plant is:

* Healthy
* Early Blight
* Late Blight

The application provides quick and accurate disease diagnosis, enabling timely treatment and better crop management.

---

## 🎯 Objectives

* Detect potato leaf diseases automatically using image processing and deep learning.
* Reduce dependency on manual inspection.
* Provide fast and accurate disease prediction.
* Assist farmers in making informed agricultural decisions.
* Create a user-friendly web interface for disease diagnosis.

---

## 🛠 Technologies Used

### Frontend

* HTML5
* CSS3
* JavaScript

### Backend

* Python
* Flask

### Machine Learning / Deep Learning

* TensorFlow
* Keras
* NumPy
* OpenCV
* Matplotlib

### Development Tools

* VS Code
* Git
* GitHub

---

## 📂 Dataset

The model is trained using a potato leaf disease dataset containing images from three classes:

1. Potato Healthy
2. Potato Early Blight
3. Potato Late Blight

Dataset images are preprocessed before training to improve model performance and prediction accuracy.

---

## 🧠 Model Architecture

The disease classification model is built using a Convolutional Neural Network (CNN).

### Workflow

1. Image Upload
2. Image Preprocessing
3. Feature Extraction using CNN
4. Disease Classification
5. Prediction Display

The model learns disease-specific patterns such as:

* Leaf discoloration
* Brown spots
* Necrotic lesions
* Blight symptoms

---

## 🚀 Features

✅ Upload potato leaf images

✅ Automatic disease detection

✅ Real-time prediction results

✅ User-friendly interface

✅ Deep learning-based classification

✅ Accurate disease diagnosis

---

## 📸 Application Workflow

```text
User Uploads Image
        │
        ▼
Image Preprocessing
        │
        ▼
CNN Model Prediction
        │
        ▼
Disease Classification
        │
        ▼
Display Result
```

---

## ⚙️ Installation

### Clone Repository

```bash
git clone https://github.com/amosgaikwad/PotatoDiseaseDetectionSystem.git
cd PotatoDiseaseDetectionSystem
```

### Create Virtual Environment

```bash
python -m venv venv
```

### Activate Environment

Windows:

```bash
venv\Scripts\activate
```

Linux/Mac:

```bash
source venv/bin/activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Run Application

```bash
python app.py
```

---

## 📊 Results

The trained model successfully classifies potato leaf diseases into:

| Disease Type | Description                              |
| ------------ | ---------------------------------------- |
| Healthy      | No disease symptoms detected             |
| Early Blight | Fungal disease causing brown lesions     |
| Late Blight  | Severe disease causing rapid crop damage |

The model achieves high classification accuracy on the test dataset.

---

## 🌱 Future Enhancements

* Support additional crop diseases.
* Mobile application integration.
* Real-time camera detection.
* Disease treatment recommendations.
* Cloud deployment.
* Multi-language support for farmers.

---

## 👨‍💻 Author

** Amos Gaikwad, Shreyash Bhagat, Praj Tarapurkar, Aadarsh Rajput**

B.Tech Computer Science Engineering

MIT ADT University

---

## 📜 License

This project is developed for educational and research purposes.

Feel free to use and modify the project with proper attribution.
