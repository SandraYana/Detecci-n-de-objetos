import torch
import torchvision
from torchvision import transforms
from PIL import Image
import cv2

COCO_CLASSES = [
    '__background__', 'person', 'bicycle', 'car', 'motorcycle',
    'airplane', 'bus', 'train', 'truck', 'boat', 'traffic light',
    'fire hydrant', 'N/A', 'stop sign', 'parking meter', 'bench',
    'bird', 'cat', 'dog', 'horse', 'sheep', 'cow', 'elephant',
    'bear', 'zebra', 'giraffe', 'N/A', 'backpack', 'umbrella',
    'N/A', 'N/A', 'handbag', 'tie', 'suitcase', 'frisbee',
    'skis', 'snowboard', 'sports ball', 'kite', 'baseball bat',
    'baseball glove', 'skateboard', 'surfboard', 'tennis racket',
    'bottle', 'N/A', 'wine glass', 'cup', 'fork', 'knife',
    'spoon', 'bowl', 'banana', 'apple', 'sandwich', 'orange',
    'broccoli', 'carrot', 'hot dog', 'pizza', 'donut', 'cake',
    'chair', 'couch', 'potted plant', 'bed', 'N/A',
    'dining table', 'N/A', 'N/A', 'toilet', 'N/A', 'tv',
    'laptop', 'mouse', 'remote', 'keyboard', 'cell phone',
    'microwave', 'oven', 'toaster', 'sink', 'refrigerator',
    'N/A', 'book', 'clock', 'vase', 'scissors',
    'teddy bear', 'hair drier', 'toothbrush'
]

class FasterRCNNDetector:

    def __init__(self):

        self.model = torchvision.models.detection.fasterrcnn_resnet50_fpn(
            weights="DEFAULT"
        )

        self.model.eval()

    def detect(self, image_path):
        annotated, _ = self.detect_with_info(image_path)
        return annotated

    def detect_with_info(self, image_path, threshold=0.7):

        image = Image.open(image_path).convert("RGB")

        tensor = transforms.ToTensor()(image)

        with torch.no_grad():
            prediction = self.model([tensor])

        image_cv = cv2.cvtColor(
            cv2.imread(image_path),
            cv2.COLOR_BGR2RGB
        )

        boxes = prediction[0]["boxes"]
        labels = prediction[0]["labels"]
        scores = prediction[0]["scores"]
        detections = []

        for box, label, score in zip(boxes, labels, scores):

            score_value = float(score)

            if score_value > threshold:

                x1, y1, x2, y2 = map(int, box.tolist())

                class_name = COCO_CLASSES[int(label)]
                detections.append({
                    "class": class_name,
                    "score": score_value,
                    "box": (x1, y1, x2, y2)
                })

                cv2.rectangle(
                    image_cv,
                    (x1, y1),
                    (x2, y2),
                    (255, 0, 0),
                    2
                )

                cv2.putText(
                    image_cv,
                    f"{class_name} {score_value:.2f}",
                    (x1, y1 - 10),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    0.5,
                    (255, 0, 0),
                    2
                )

        return image_cv, detections
