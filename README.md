# 🚀 Real-Time Object Detection Dashboard (YOLOv8)

## 📌 Project Overview

This project is a **Real-Time Object Detection System** built using **YOLOv8 (You Only Look Once)**. It detects multiple objects from both **uploaded images and live webcam feed** using deep learning.

The system is integrated with a **modern Streamlit dashboard**, allowing users to interact with the AI model in real time.

---

## 🎯 Features

* 📷 Image object detection (upload images)
* 🎥 Real-time webcam detection
* 🧠 Deep learning-based inference using YOLOv8
* 📦 Bounding boxes with labels and confidence scores
* 🎚 Adjustable confidence threshold
* 🖥 Modern dashboard UI (Streamlit)

---

## 🧰 Technology Stack

Python, YOLOv8 (Ultralytics), OpenCV, PyTorch, NumPy, Streamlit

---

## 🧠 How It Works

1. User selects input mode (Image Upload / Webcam)
2. Image or video frames are captured
3. Input is passed to YOLOv8 model
4. Model detects objects using deep learning
5. Bounding boxes are drawn with confidence scores
6. Results are displayed in the Streamlit dashboard

---

## 📁 Project Structure

```
yolo-project/
│
├── app.py           # Streamlit UI
├── detector.py      # YOLO detection logic
├── requirements.txt
├── .gitignore
└── README.md
```

---

## ▶️ Installation & Setup

### 1. Clone Repository

```
git clone https://github.com/AbdulWahab44/Real-time-object-detection-system.git
cd Real-time-object-detection-system
```

### 2. Create Virtual Environment (Optional)

```
python -m venv .venv
source .venv/bin/activate   # Mac/Linux
.venv\Scripts\activate      # Windows
```

### 3. Install Dependencies

```
pip install -r requirements.txt
```

---

## ▶️ Run the Application

```
streamlit run app.py
```

👉 Open in browser: http://localhost:8501

---

## 📌 Use Cases

* 🛡 CCTV & surveillance systems
* 🚗 Traffic monitoring
* 🏙 Smart city applications
* 🛍 Retail analytics
* 🎓 AI learning projects

---

## 🚀 Future Improvements

* Custom dataset training (Roboflow + YOLO)
* Object tracking (DeepSORT)
* Object counting dashboard
* API deployment (FastAPI)
* Cloud deployment (AWS / Render)

---

## 💡 Key Learning Outcomes

* Computer Vision fundamentals
* Object detection using YOLO
* Deep learning model inference
* Real-time video processing
* Streamlit web app development

---

---

## 🤝 Contributing

Feel free to fork this repository and improve the project.

---

## ⭐ Support

If you like this project, give it a ⭐ on GitHub!
