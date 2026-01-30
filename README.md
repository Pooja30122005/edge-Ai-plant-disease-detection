# Plant Disease Edge-AI System

Edge-AI system for detecting plant diseases from leaf images and environmental sensors, predicting spread, and delivering alerts and recommendations via a dashboard.

## Quick Start

1. Run the demo (no external dependencies required):

```powershell
python d:/plant-disease-edge-ai/demo/run_demo.py
```

2. See generated sample output: `d:/plant-disease-edge-ai/demo/output/demo_output.json`

## Project Structure

- `architecture.md` — system design and modules
- `edge/` — edge-side inference helpers
- `backend/` — API stub (FastAPI)
- `frontend/` — simple static dashboard
- `demo/` — runnable demo that simulates detections and forecasts
