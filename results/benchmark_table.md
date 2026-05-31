# ClosedMfgAI — Benchmark Results

## Table III: YOLOv8 on NEU Surface Defect Database

Hardware: NVIDIA Tesla T4 GPU · Ultralytics 8.4.57 · PyTorch 2.11.0+cu128

| Model | mAP@0.5 | mAP@0.5:0.95 | Precision | Recall | Params | T4 Latency | Jetson Est. |
|:------|--------:|-------------:|----------:|-------:|-------:|-----------:|------------:|
| **YOLOv8l** | **74.1%** | **40.2%** | 67.5% | 67.2% | 43.6M | **15.8ms** | ~40ms |
| YOLOv8n | 73.6% | 40.1% | 69.1% | 69.4% | **3.0M** | **2.1ms** | ~5-6ms |
| YOLOv8s | 73.3% | 39.1% | 68.5% | 65.3% | 11.2M | ~4ms | ~10ms |
| YOLOv8m | 73.2% | 39.1% | 69.9% | 65.3% | 25.9M | 9.7ms | ~24ms |

## Table IV: Per-Class Results (YOLOv8l best.pt)

| Class | mAP@0.5 | mAP@0.5:0.95 | Precision | Recall | Instances |
|:------|--------:|-------------:|----------:|-------:|----------:|
| Patches | 91.8% | 60.1% | 80.7% | 85.5% | 193 |
| Scratches | 84.4% | 44.6% | 50.0% | 90.9% | 121 |
| Pitted surface | 81.1% | 43.5% | 77.2% | 72.4% | 87 |
| Inclusion | 81.0% | 45.1% | 68.8% | 77.4% | 159 |
| Rolled-in scale | 55.6% | 24.7% | 61.6% | 45.0% | 132 |
| Crazing | 50.6% | 23.2% | 66.8% | 32.3% | 162 |
| **All** | **74.1%** | **40.2%** | **67.5%** | **67.2%** | **854** |

## Weights Location (Google Drive)
- `yolov8l_neu/weights/best.pt` — 87.7MB, 43.6M params
- `yolov8m_neu-2/weights/best.pt` — 52.0MB, 25.9M params  
- `yolov8n_neu-2/weights/best.pt` — 6.3MB, 3.0M params
- `yolov8s_neu-3/weights/best.pt` — ~21MB, 11.2M params
