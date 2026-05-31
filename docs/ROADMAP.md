# ClosedMfgAI — Research & Commercial Roadmap

> This document outlines the 3-year research programme conducted under the MEng in Intelligent Manufacturing and Control Engineering at ZUST (2026–2029) and the parallel commercial path toward the first production-grade, closed-loop, LLM-native manufacturing quality intelligence system.

---

## The Vision

Manufacturing quality AI is stuck in the 2010s. Every system on the market — from Cognex's $7,000 vision cameras to venture-backed software platforms — is a **detect-and-alert** system. They find defects. They notify operators. They stop there.

The logical next step — using that detection event to automatically correct the upstream process parameter that caused the defect — has not been shipped by anyone. Not Cognex. Not Keyence. Not Landing AI. Not Siemens.

ClosedMfgAI is building it.

---

## Year 1: Foundation (Sept 2026 – Aug 2027)

### Research deliverables
- [x] **Paper 1:** YOLOv8 benchmark on NEU Surface Defect Database (this repo)
- [ ] **Paper 1 extended:** MVTec AD benchmark (pixel-mask-to-bbox conversion complete)
- [ ] **ZADD-1.0 dataset:** 1,000+ labeled automotive defect images from ZUST partner factory
- [ ] **Paper 2:** LLM process optimization agent — architecture, RAG design, automotive process evaluation

### IP actions
- [ ] File US provisional patent (core closed-loop architecture)
- [ ] CNIPA Chinese patent application (Year 1 Q3)

### Commercial actions  
- [ ] Identify 1 Zhejiang automotive Tier-1 supplier for free data-sharing pilot
- [ ] Attend CIIF (China International Industry Fair, Shanghai, Nov 2026)
- [ ] Approach CATL Innovation Lab with Paper 1 + patent pending

**Milestone to advance:** Published Paper 1 (arXiv), paying pilot customer identified, provisional patent filed.

---

## Year 2: Integration (Sept 2027 – Aug 2028)

### Research deliverables
- [ ] **Paper 3:** Full closed-loop system — vision + LLM + PLC, factory-validated with measurable OEE improvement
- [ ] **Paper 4:** Battery cell assembly verification — 100% coverage inspection for BYD/CATL blade battery production

### IP actions
- [ ] PCT international patent application (within 12 months of provisional)
- [ ] Trade secret protection: proprietary datasets, fine-tuned weights, production system

### Commercial actions
- [ ] First paid pilot ($5K–$15K for 90-day proof-of-concept)
- [ ] Approach BYD Technology Innovation Partner programme (with 1 published paper + patent pending)
- [ ] Register ClosedMfgAI company (Nigeria or Delaware)

**Milestone to advance:** Paper 3 accepted, reference customer in advisory-mode deployment with documented yield improvement, PCT filed.

---

## Year 3: Commercialization (Sept 2028 – July 2029)

### Research deliverables
- [ ] **Paper 5:** Vision-guided 6-DOF pose estimation for automotive bin picking
- [ ] **Paper 6:** LLM-optimized battery formation cycling (target: Journal of Power Sources)

### Commercial actions
- [ ] OEM letter of intent from CATL or BYD for production deployment
- [ ] Series A fundraise or strategic acquisition conversation
- [ ] Target: $200K–$500K ARR from paid pilots

**Exit scenario:** Strategic acquisition by Cognex, Keyence, Zebra, Teledyne, or Chinese OEM CVC within 3–5 years post-graduation at $30M–$500M depending on OEM anchor deployment.

---

## Closed-Loop Deployment Phases

All closed-loop deployments follow this sequence. Never skip phases.

```
Phase 1: Shadow mode (weeks 1-4)
  AI detects defects + recommends corrections → logged only
  Operators validate: are recommendations sensible?

Phase 2: Advisory mode (weeks 5-12)
  Recommendations shown to operator with 1-click approval
  Operator clicks approve → setpoint written to PLC
  Builds operator trust + safety record

Phase 3: Supervised auto mode (months 4+)
  AI auto-applies corrections within defined safe bounds
  Human override always available
  Statistical monitoring for drift

Phase 4: Full autonomous mode (validated site only)
  Continuous closed-loop, human in supervisory role
  Requires: 3 months advisory data, safety sign-off, cyber audit
```

---

## Target Publications Timeline

| Paper | Target journal | IF | Target date |
|:------|:--------------|:---|:-----------|
| Paper 1: YOLOv8 NEU-DET benchmark | IEEE Trans. Industrial Informatics | 11.7 | Q1 2027 |
| Paper 2: LLM process optimization | IEEE Trans. Automation Science & Engineering | 5.9 | Q3 2027 |
| Paper 3: Closed-loop factory system | Robotics & Computer-Integrated Manufacturing | 10.4 | Q2 2028 |
| Paper 4: Battery assembly verification | J. Manufacturing Systems | 12.1 | Q4 2028 |
| Paper 5: 6-DOF pose estimation | IEEE Trans. Automation Science & Engineering | 5.9 | Q2 2029 |
| Paper 6: Formation cycle optimization | Journal of Power Sources | 9.2 | Q3 2029 |
