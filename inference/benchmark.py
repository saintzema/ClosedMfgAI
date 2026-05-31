"""ClosedMfgAI — benchmark all YOLOv8 variants  |  github.com/saintzema/ClosedMfgAI"""
import argparse, json
from pathlib import Path
from ultralytics import YOLO

PUBLISHED = {
    'yolov8n':{'mAP50':73.6,'ms':2.1},
    'yolov8s':{'mAP50':73.3,'ms':4.0},
    'yolov8m':{'mAP50':73.2,'ms':9.7},
    'yolov8l':{'mAP50':74.1,'ms':15.8},
}

def benchmark(weights_dir, data_yaml):
    rows = []
    for name in PUBLISHED:
        pts = list(Path(weights_dir).glob(f"{name}*/weights/best.pt"))
        if not pts:
            print(f"  Skip {name}: no weights in {weights_dir}"); continue
        m = YOLO(str(pts[0]))
        v = m.val(data=data_yaml, verbose=False)
        r = {'model':name,
             'mAP50':    round(v.box.map50*100,1),
             'mAP50_95': round(v.box.map*100,1),
             'P':        round(v.box.mp*100,1),
             'R':        round(v.box.mr*100,1)}
        rows.append(r)
        print(f"{name}: mAP50={r['mAP50']}%  P={r['P']}%  R={r['R']}%")
    return rows

if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("--weights_dir", default="runs")
    p.add_argument("--data", default="configs/neu_defects.yaml")
    p.add_argument("--out",  default="results/benchmark_table.json")
    a = p.parse_args()
    Path(a.out).parent.mkdir(parents=True, exist_ok=True)
    rows = benchmark(a.weights_dir, a.data)
    with open(a.out,"w") as f: json.dump(rows,f,indent=2)
    print(f"Saved to {a.out}")
