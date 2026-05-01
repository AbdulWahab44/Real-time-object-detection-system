# # detector.py
# # This file handles YOLO object detection logic

# from ultralytics import YOLO
# import cv2

# # Load pre-trained YOLOv8 model
# # yolov8n.pt = lightweight model (fast, good for demo apps)
# model = YOLO("yolov8n.pt")


# def detect_objects(image, conf_threshold=0.5):
#     """
#     This function runs YOLO object detection on an image.

#     Args:
#         image: input image (numpy array)
#         conf_threshold: confidence threshold for filtering weak detections

#     Returns:
#         annotated image with bounding boxes
#     """

#     # Run YOLO prediction
#     results = model(image, conf=conf_threshold)

#     # Draw bounding boxes on image
#     annotated_image = results[0].plot()

#     return annotated_image




# detector.py
# This file contains YOLO model and detection logic

from ultralytics import YOLO
import cv2

# Load pretrained YOLOv8 model
model = YOLO("yolov8n.pt")


def detect_objects(image, conf=0.5):
    """
    Detect objects in an image using YOLOv8
    """

    # Run YOLO prediction
    results = model(image, conf=conf)

    # Draw bounding boxes on image
    annotated_image = results[0].plot()

    return annotated_image