# 🚗 AI-Based Vehicle Identification and Owner Information Retrieval System

## 📌 Project Overview

This project presents an AI-powered system that automatically detects vehicle number plates from images or video streams, extracts the registration number using Optical Character Recognition (OCR), and retrieves corresponding owner details from a structured database.

The system integrates **Deep Learning (YOLOv8)**, **Computer Vision**, and **Data Processing (Pandas)** to create an end-to-end intelligent pipeline.

---

## 🎯 Objectives

* Detect vehicle number plates using a custom-trained YOLO model
* Extract registration numbers using OCR
* Match extracted numbers with a database
* Display owner details such as name, address, and phone number

---

## 🧠 Problem Statement

Manual vehicle identification is inefficient and error-prone. This system automates:

* Number plate detection
* Text extraction
* Owner information retrieval

---

## ⚙️ Features

* 🚀 Real-time number plate detection
* ✂️ Image cropping using slicing
* 🔤 OCR-based text extraction
* 🗂️ DataFrame-based information retrieval
* 💻 Modular and scalable code structure

---

## 📂 Dataset

The model is trained using a YOLO-format dataset from Kaggle:

👉 https://www.kaggle.com/datasets/sujaymann/car-number-plate-dataset-yolo-format

---

## 🛠️ Technologies Used

* Python
* YOLOv8 (Ultralytics)
* OpenCV
* Tesseract OCR
* Pandas
* NumPy

---

## 📁 Project Structure

```
vehicle_ai_system/
│
├── dataset/
│   ├── images/
│   ├── labels/
│   └── data.yaml
│
├── models/
│   └── best.pt
│
├── scripts/
│   ├── train.py
│   ├── detect.py
│   ├── crop.py
│   ├── ocr.py
│   ├── database.py
│   └── match.py
│
├── outputs/
│   ├── plates/
│   └── results/
│
├── main.py
├── requirements.txt
└── README.md
```

---

## 🔄 System Workflow

```
Input Image / Video
        ↓
YOLO Detection
        ↓
Bounding Box Coordinates
        ↓
Image Cropping (Slicing)
        ↓
Plate Image
        ↓
OCR (Text Extraction)
        ↓
Extracted Number
        ↓
DataFrame Matching
        ↓
Owner Details
```

---

## ⚡ Installation

### 1. Clone the Repository

```bash
git clone <your-repo-link>
cd vehicle_ai_system
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Install Tesseract OCR

Download and install from:
https://github.com/tesseract-ocr/tesseract

Then set the path in your code:

```python
pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"
```

---

## 🧪 How to Run

### Step 1: Train YOLO Model

```bash
python scripts/train.py
```

### Step 2: Run the Pipeline

```bash
python main.py
```

---

## 📊 Output

* Detected number plate
* Extracted registration number
* Owner details from database

---

## 🧾 Example Output

```
Detected Number: KL01AB1234

Owner Details:
{
 'owner': 'Arun Kumar',
 'house_name': 'Sree Villa',
 'place': 'Trivandrum',
 'phone': '9876543210'
}
```

---

## 🧪 Evaluation Criteria (Project Verification)

This project satisfies the following requirements:

✔️ YOLO custom model is created and used for detection
✔️ Number plate is identified from image/video
✔️ Image slicing is used for cropping
✔️ OCR successfully extracts text
✔️ DataFrame returns corresponding owner details

---

## 🚀 Future Enhancements

* Add real-time video processing
* Improve OCR accuracy with preprocessing
* Integrate a web UI (Gradio/Streamlit)
* Connect to a real database (SQL/Cloud)

---

## 👩‍💻 Author

**Neenupriya**
Aspiring Data Scientist

---

## 💡 Conclusion

This project demonstrates how AI can automate vehicle identification using deep learning and computer vision techniques. It provides a strong foundation for real-world applications in traffic monitoring, security, and smart city systems.

---
