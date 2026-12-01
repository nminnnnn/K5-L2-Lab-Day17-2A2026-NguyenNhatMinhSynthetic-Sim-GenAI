"""Run a COCO YOLO detector on ai_images and export editable CVAT prelabels."""
import argparse
from pathlib import Path
import sys

from ultralytics import YOLO

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from simkit.cvat import parse_xml, write_xml
from simkit.labels import ROAD


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--weights", type=Path, required=True)
    parser.add_argument("--output", type=Path, default=ROOT / "out/prelabels.xml")
    args = parser.parse_args()
    images = sorted(p for p in (ROOT / "ai_images").iterdir()
                    if p.suffix.lower() in {".png", ".jpg", ".jpeg", ".webp"})
    if not images:
        parser.error("ai_images contains no images")
    model = YOLO(args.weights)
    mapping = {"person": "person", "car": "car", "truck": "car", "bus": "bus"}
    classes = [i for i, name in model.names.items() if name in mapping]
    if set(mapping) - set(model.names.values()):
        parser.error("Use COCO weights with person, car, truck and bus classes")
    sizes, annotations = {}, {}
    for path in images:
        result = model.predict(path, conf=0.20, imgsz=1280, classes=classes, verbose=False)[0]
        height, width = result.orig_shape
        sizes[path.name] = (width, height)
        rows = []
        for box in result.boxes:
            x, y, r, b = box.xyxy[0].round().int().tolist()
            if min(r - x, b - y) < 20:
                continue
            rows.append({"label": mapping[model.names[int(box.cls.item())]],
                         "bounds": [x, y, r, b], "occluded": "0",
                         "attributes": {"source": "auto"}})
        annotations[path.name] = rows
    args.output.parent.mkdir(parents=True, exist_ok=True)
    write_xml(args.output, "Day17-ai-images", sizes, annotations)
    parse_xml(args.output, "Day17-ai-images", sizes, ROAD)
    print(f"{len(images)} images, {sum(map(len, annotations.values()))} boxes -> {args.output}")


if __name__ == "__main__":
    main()
