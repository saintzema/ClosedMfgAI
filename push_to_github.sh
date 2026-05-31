#!/bin/bash
# ClosedMfgAI — Push repo to GitHub
# Run this script from the ClosedMfgAI/ directory
# Requires: git, and your GitHub credentials

REPO_URL="https://github.com/saintzema/ClosedMfgAI.git"

echo "Initialising git repo..."
git init
git add .
git status

echo ""
echo "Committing all files..."
git commit -m "feat: initial repo — YOLOv8 NEU-DET benchmark, closed-loop architecture, training notebook

- Complete benchmark: YOLOv8n/s/m/l on NEU Surface Defect Database
- Best result: YOLOv8l 74.1% mAP@0.5, YOLOv8n 73.6% at 2.1ms T4
- Full Colab training notebook with VOC→YOLO conversion
- Inference scripts: detect.py and benchmark.py
- System architecture: closed-loop vision→LLM→PLC
- Research roadmap: 3-year plan, 6 target papers
- Competitive analysis: Cognex, Keyence, Landing AI, Chinese players
- Acquisition thesis: \$30M-\$500M exit range

Paper 1 preprint: arxiv.org/abs/XXXX.XXXXX (update when live)"

echo ""
echo "Pushing to GitHub..."
git branch -M main
git remote add origin $REPO_URL
git push -u origin main

echo ""
echo "Done! Check: https://github.com/saintzema/ClosedMfgAI"
