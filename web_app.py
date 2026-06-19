import time
import uuid
from pathlib import Path

import cv2
from flask import Flask, jsonify, render_template, request
from werkzeug.utils import secure_filename

from models.faster_rcnn import FasterRCNNDetector
from models.yolo_detector import YOLODetector


BASE_DIR = Path(__file__).resolve().parent
UPLOAD_DIR = BASE_DIR / "static" / "uploads"
RESULT_DIR = BASE_DIR / "static" / "results"
ALLOWED_EXTENSIONS = {".jpg", ".jpeg", ".png", ".bmp", ".webp"}

UPLOAD_DIR.mkdir(parents=True, exist_ok=True)
RESULT_DIR.mkdir(parents=True, exist_ok=True)

app = Flask(__name__)
faster_detector = None
yolo_detector = None


def allowed_file(filename):
    return Path(filename).suffix.lower() in ALLOWED_EXTENSIONS


def ensure_runtime_dirs():
    UPLOAD_DIR.mkdir(parents=True, exist_ok=True)
    RESULT_DIR.mkdir(parents=True, exist_ok=True)


def get_detectors():
    global faster_detector, yolo_detector

    if faster_detector is None:
        faster_detector = FasterRCNNDetector()
    if yolo_detector is None:
        yolo_detector = YOLODetector()

    return faster_detector, yolo_detector


def estimate_box_quality(detections):
    if not detections:
        return {"label": "Sin detecciones", "score": 0}

    average_confidence = sum(item["score"] for item in detections) / len(detections)
    if average_confidence >= 0.75:
        return {"label": "Alta", "score": 90}
    if average_confidence >= 0.5:
        return {"label": "Media", "score": 65}
    return {"label": "Baja", "score": 35}


def run_detector(detector, image_path, output_path):
    ensure_runtime_dirs()
    start = time.perf_counter()
    annotated, detections = detector.detect_with_info(str(image_path))
    elapsed = time.perf_counter() - start
    average_confidence = (
        sum(item["score"] for item in detections) / len(detections)
        if detections
        else 0
    )
    box_quality = estimate_box_quality(detections)

    image_bgr = cv2.cvtColor(annotated, cv2.COLOR_RGB2BGR)
    cv2.imwrite(str(output_path), image_bgr)

    return {
        "image_url": f"/static/results/{output_path.name}",
        "time": round(elapsed, 2),
        "count": len(detections),
        "metrics": {
            "inference_time": round(elapsed, 2),
            "detected_objects": len(detections),
            "average_confidence": round(average_confidence * 100, 2),
            "box_quality": box_quality,
        },
        "detections": [
            {
                "class": item["class"],
                "score": round(item["score"], 3),
                "box": list(item["box"]),
            }
            for item in detections
        ],
    }


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/analyze", methods=["POST"])
def analyze():
    ensure_runtime_dirs()

    if "image" not in request.files:
        return jsonify({"error": "No se recibio ninguna imagen."}), 400

    image = request.files["image"]
    if not image.filename:
        return jsonify({"error": "Selecciona una imagen."}), 400

    if not allowed_file(image.filename):
        return jsonify({"error": "Formato no permitido. Usa JPG, PNG, BMP o WEBP."}), 400

    safe_name = secure_filename(image.filename)
    run_id = uuid.uuid4().hex
    upload_path = UPLOAD_DIR / f"{run_id}_{safe_name}"
    image.save(upload_path)

    faster, yolo = get_detectors()
    faster_output = RESULT_DIR / f"{run_id}_faster.jpg"
    yolo_output = RESULT_DIR / f"{run_id}_yolo.jpg"

    return jsonify({
        "original_url": f"/static/uploads/{upload_path.name}",
        "faster": run_detector(faster, upload_path, faster_output),
        "yolo": run_detector(yolo, upload_path, yolo_output),
    })


@app.errorhandler(Exception)
def handle_error(error):
    app.logger.exception(error)
    return jsonify({"error": f"Error interno del servidor: {error}"}), 500


if __name__ == "__main__":
    app.run(debug=True)
