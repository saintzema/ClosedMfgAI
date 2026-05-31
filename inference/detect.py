"""ClosedMfgAI — inference  |  github.com/saintzema/ClosedMfgAI"""
import argparse
from pathlib import Path
from ultralytics import YOLO

CLASSES = ['crazing','inclusion','patches','pitted_surface','rolled-in_scale','scratches']

def run(weights, source, conf=0.25, save=True):
    model = YOLO(weights)
    results = model.predict(source=source, conf=conf, save=save, line_width=2)
    for r in results:
        if r.boxes is None or len(r.boxes) == 0:
            print("  No defects detected"); continue
        for box in r.boxes:
            cls = int(box.cls[0]); c = float(box.conf[0])
            print(f"  [{CLASSES[cls]}] conf={c:.3f}  box={box.xyxy[0].tolist()}")
    return results

if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("--weights", required=True)
    p.add_argument("--source",  required=True)
    p.add_argument("--conf",    type=float, default=0.25)
    a = p.parse_args()
    run(a.weights, a.source, a.conf)
