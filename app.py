# # app.py
# # Streamlit UI for YOLO Object Detection

# import streamlit as st
# import cv2
# import numpy as np
# from detector import detect_objects

# # -----------------------------
# # PAGE CONFIG
# # -----------------------------
# st.set_page_config(page_title="YOLO Object Detection", layout="wide")

# st.title("🚀 Real-Time Object Detection using YOLOv8")
# st.write("Upload an image and the AI will detect objects in it")

# # -----------------------------
# # SIDEBAR OPTIONS
# # -----------------------------
# st.sidebar.header("⚙️ Settings")

# confidence = st.sidebar.slider(
#     "Confidence Threshold",
#     0.1, 1.0, 0.5
# )

# # -----------------------------
# # FILE UPLOADER
# # -----------------------------
# uploaded_file = st.file_uploader(
#     "Upload Image",
#     type=["jpg", "jpeg", "png"]
# )

# # -----------------------------
# # MAIN LOGIC
# # -----------------------------
# if uploaded_file is not None:

#     # Convert file to OpenCV format
#     file_bytes = np.asarray(bytearray(uploaded_file.read()), dtype=np.uint8)
#     image = cv2.imdecode(file_bytes, 1)

#     # Show original image
#     st.subheader("Original Image")
#     st.image(image, channels="BGR")

#     # Run YOLO detection
#     st.subheader("Detected Objects")

#     result_image = detect_objects(image, confidence)

#     # Show result image
#     st.image(result_image, channels="BGR")

# else:
#     st.info("Please upload an image to start detection")



# app.py
# Modern YOLO Dashboard UI (Streamlit)

import streamlit as st
import cv2
import numpy as np
from detector import detect_objects

# -------------------------
# PAGE CONFIG
# -------------------------
st.set_page_config(
    page_title="AI Object Detection Dashboard",
    layout="wide"
)

# -------------------------
# HEADER
# -------------------------
st.title("Real-Time Object Detection using YOLOv8")
st.write("Upload an image or use webcam for real-time detection")

# -------------------------
# SIDEBAR CONTROLS
# -------------------------
st.sidebar.header("⚙️ Controls")

confidence = st.sidebar.slider("Confidence Threshold", 0.1, 1.0, 0.5)

mode = st.sidebar.radio(
    "Select Mode",
    ["📷 Image Upload", "🎥 Webcam Live"]
)

# -------------------------
# MAIN LAYOUT
# -------------------------
col1, col2 = st.columns(2)

# =========================
# 📷 IMAGE MODE
# =========================
if mode == "📷 Image Upload":

    with col1:
        st.subheader("Upload Image")
        uploaded_file = st.file_uploader(
            "Choose an image",
            type=["jpg", "jpeg", "png"]
        )

    if uploaded_file is not None:

        # Convert image
        file_bytes = np.asarray(bytearray(uploaded_file.read()), dtype=np.uint8)
        image = cv2.imdecode(file_bytes, 1)

        with col1:
            st.image(image, caption="Original Image", use_container_width=True)

        # Run YOLO
        result = detect_objects(image, confidence)

        with col2:
            st.image(result, caption="Detected Objects", use_container_width=True)


# =========================
# 🎥 WEBCAM MODE
# =========================
elif mode == "🎥 Webcam Live":

    st.subheader("Live Webcam Detection")

    run = st.checkbox("Start Camera")

    FRAME_WINDOW = st.image([])

    if run:

        cap = cv2.VideoCapture(0)

        while cap.isOpened():

            ret, frame = cap.read()
            if not ret:
                break

            # YOLO detection
            frame = detect_objects(frame, confidence)

            # Show frame
            FRAME_WINDOW.image(frame, channels="BGR", use_container_width=True)

        cap.release()