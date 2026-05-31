# ClosedMfgAI — System Architecture

## Closed-Loop Architecture Overview

```
┌──────────────────────────────────────────────────────────────────────────┐
│                         PRODUCTION LINE                                   │
│                                                                            │
│  Conveyor ──→ [Camera Station] ──→ [Edge Node] ──→ [Quality Gate]       │
│                      │                  │                                  │
│                      │                  ↓                                  │
│                      │          ┌──────────────┐                          │
│                      │          │  YOLOv8 Edge │ ← INT8 TensorRT         │
│                      │          │  Inference   │   <16ms latency          │
│                      │          └──────┬───────┘                          │
│                      │                 │                                   │
│                      │         Defect Event                                │
│                      │                 ↓                                   │
│                      │          ┌──────────────┐                          │
│                      │          │  LLM Agent   │ ← RAG over:             │
│                      │          │  (Reasoning) │   - Process docs        │
│                      │          └──────┬───────┘   - IATF 16949          │
│                      │                 │             - AIAG FMEA          │
│                      │         Recommendation        - OEM standards      │
│                      │                 ↓                                   │
│                      │          ┌──────────────┐                          │
│                      │          │  Operator UI │ → Approve / Reject      │
│                      │          └──────┬───────┘                          │
│                      │                 │ (advisory/auto mode)              │
│                      │                 ↓                                   │
│                      │          ┌──────────────┐                          │
│                      └──────────│  PLC / SCADA │ ← Corrected setpoints   │
│                                 └──────────────┘                          │
└──────────────────────────────────────────────────────────────────────────┘
```

## Layer Details

### 1. Vision Layer
- **Model:** YOLOv8n (efficiency-optimal) or YOLOv8l (accuracy-optimal)
- **Hardware:** NVIDIA Jetson Orin NX 16GB or AGX Orin 64GB
- **Latency:** 2.1ms (YOLOv8n) – 15.8ms (YOLOv8l) on T4; ~2.5–3× on Jetson
- **Output:** Bounding boxes + class labels + confidence scores + Grad-CAM heatmap

### 2. Reasoning Layer (LLM Agent)
- **Model:** Llama 3 8B Instruct (local) or GPT-4o (cloud escalation)
- **RAG corpus:** IATF 16949, AIAG FMEA library, OEM-specific process specs, welding procedures
- **Tools:** SCADA historian query, SPC data reader, process parameter writer (with safeguards)
- **Output:** Natural-language root cause explanation + specific parameter recommendation

### 3. Action Layer
- **Protocols:** OPC-UA (Siemens/Beckhoff PLCs), Modbus TCP (legacy), REST (cloud SCADA)
- **Safety:** ISO 26262 ASIL-B compliant watchdog, safe-state fallback, human override
- **Latency target:** Defect detection → parameter write: <3 seconds (advisory mode)

## Latency Budget

```
Camera exposure:          10ms
Image transfer:           5ms
YOLOv8n inference:        6ms (Jetson Orin NX, est.)
Post-processing:          3ms
LLM root-cause:        1500ms (local 8B model)
Operator confirm:        [human]
PLC write + apply:        2ms
Total (advisory mode): ~1.5 seconds to recommendation
Total (auto mode):     <2 seconds end-to-end
```

## Deployment Topology

```
Factory Network (OT zone)
├── Edge Node 1 (Jetson Orin NX) ← Camera array, PLC OPC-UA
├── Edge Node 2 (Jetson Orin NX) ← Second inspection station
└── Factory Gateway
    ├── Local model serving (offline-first)
    ├── Event log sync (when connected)
    └── [Optional] Cloud escalation for complex cases
```
