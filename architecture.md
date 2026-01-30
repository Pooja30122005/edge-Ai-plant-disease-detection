## System Design — Plant Disease Edge-AI

### Overview
- Edge devices (smart-cameras / embedded boards) capture leaf images and local environmental sensors (temp, humidity, soil moisture, rainfall).
- Edge inference detects disease presence and severity (low/medium/high) with low latency; only metadata and compressed alerts are sent to cloud/backend for aggregation and forecasting.
- Backend aggregates reports from fields, runs spread forecasting, and exposes APIs for dashboard and mobile apps.

### Modules

**Edge Module**
- Image capture & preprocessing
- On-device model (lightweight CNN like MobileNet/V3 or quantized model) for per-leaf disease detection
- Sensor reader (temperature, humidity, soil moisture, rainfall)
- Local risk scoring and thresholded alerts
- Communication: MQTT/HTTP to gateway or direct TLS-secured POST

**Gateway / Aggregator**
- Receives edge alerts, stores events, optionally re-checks images
- Provides caching and batch upload to cloud

**Backend**
- API server (FastAPI) for ingestion and dashboard
- Time-series DB (InfluxDB / PostgreSQL + Timescale) for sensor/event data
- Forecasting service (epidemiological or data-driven model) to predict spread
- Alerting engine (rules + ML) to send notifications

**Frontend Dashboard**
- Web/Mobile UI showing map, real-time alerts, risk classification and recommendations

### Edge Architecture
- Device: Camera + MCU/SoC (Raspberry Pi, Jetson Nano, Coral Edge TPU)
- On-device model: quantized MobileNet or small custom CNN (<10MB)
- Inference pipeline: capture -> crop leaf -> normalize -> run model -> post-process
- Real-time decisions: immediate low-latency detection and local recommendation; batch image uploads for retraining

### Data Flow
1. Periodic image capture + sensor read
2. On-device inference -> produce detection {disease, confidence}
3. Compute composite risk score with sensor favorability factors
4. If above threshold, send alert to backend (image optional)
5. Backend aggregates, runs spread forecasts, and pushes notifications

### Tech Stack Suggestions
- Edge: Python (TensorFlow Lite), C++ (optional), MQTT/HTTP, SQLite local storage
- Backend: Python FastAPI, PostgreSQL/Timescale, Redis, Celery for async jobs
- Forecasting: Python (statsmodels, Prophet, or custom SIR-like model), PyTorch/TensorFlow for learned models
- Frontend: React or Vue, Mapbox/Leaflet for field maps, PWA for mobile

### Expected Outputs
- Per-capture detection: {timestamp, device_id, location, disease_label, confidence}
- Per-field risk: Low/Medium/High, composite score
- Forecast: next-n days predicted infected percent or risk index per field
- Alerts: push notification, SMS/email (depending on integration)
- Recommendations: targeted actions (localized spraying, isolation, irrigation change, inspection)

### Security & Privacy
- Use TLS for transport, signed device certificates, minimal PII in messages, and local image retention policies
