from ultralytics import YOLO
import cv2

class YOLODetector:

    def __init__(self):

        self.model = YOLO("yolov8n.pt")

    def detect(self, image_path):
        annotated, _ = self.detect_with_info(image_path)
        return annotated

    def detect_with_info(self, image_path):

        image = cv2.imread(image_path)

        results = self.model(image)
        result = results[0]

        annotated = result.plot()

        annotated = cv2.cvtColor(
            annotated,
            cv2.COLOR_BGR2RGB
        )

        detections = []
        names = result.names

        for box in result.boxes:
            class_id = int(box.cls[0])
            detections.append({
                "class": names[class_id],
                "score": float(box.conf[0]),
                "box": tuple(map(int, box.xyxy[0].tolist()))
            })

        return annotated, detections
