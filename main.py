import matplotlib.pyplot as plt

from models.faster_rcnn import FasterRCNNDetector
from models.yolo_detector import YOLODetector

IMAGE_PATH = "datasets/imagenes/test.jpg"

print("Procesando Faster R-CNN...")

faster = FasterRCNNDetector()

faster_result = faster.detect(IMAGE_PATH)

print("Procesando YOLO...")

yolo = YOLODetector()

yolo_result = yolo.detect(IMAGE_PATH)

plt.figure(figsize=(14,7))

plt.subplot(1,2,1)
plt.imshow(faster_result)
plt.title("Faster R-CNN")
plt.axis("off")

plt.subplot(1,2,2)
plt.imshow(yolo_result)
plt.title("YOLOv8")
plt.axis("off")

plt.tight_layout()
plt.show()