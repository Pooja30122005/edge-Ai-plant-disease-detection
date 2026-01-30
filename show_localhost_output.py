#!/usr/bin/env python3
"""
Simple test script to demonstrate localhost output without starting a server
Shows API responses and dashboard output
"""
import json
from pathlib import Path

project_dir = Path(__file__).resolve().parent

def main():
    print("=" * 80)
    print("🌾 PLANT DISEASE EDGE-AI - LOCALHOST OUTPUT DEMONSTRATION")
    print("=" * 80)
    print()
    
    # Load demo data
    demo_file = project_dir / "demo" / "output" / "demo_output.json"
    with open(demo_file) as f:
        demo_data = json.load(f)
    
    print("📍 SERVER ENDPOINTS:")
    print()
    print("   http://localhost:8080              → Frontend Dashboard")
    print("   http://localhost:8080/api/health   → Health Check")
    print("   http://localhost:8080/api/demo     → Demo Data (JSON)")
    print()
    print("=" * 80)
    print()
    
    # 1. Health endpoint
    print("1️⃣  GET /api/health")
    print("-" * 80)
    health_response = {"status": "ok"}
    print("Response:")
    print(json.dumps(health_response, indent=2))
    print()
    print()
    
    # 2. Demo endpoint
    print("2️⃣  GET /api/demo")
    print("-" * 80)
    print("Response:")
    print(json.dumps(demo_data, indent=2))
    print()
    print()
    
    # 3. Frontend rendering
    print("3️⃣  FRONTEND DASHBOARD OUTPUT")
    print("-" * 80)
    print()
    print("🌾 Plant Disease Detection Dashboard (Demo)")
    print()
    print("Field Risk Assessment")
    print(f"  Risk Level:               {demo_data['risk']['class']}")
    print(f"  Risk Score:               {demo_data['risk']['score']} / 1.0")
    print(f"  Environment Favorability: {demo_data['env_score']} / 1.0")
    print(f"  Generated:                {demo_data['generated_at']}")
    print()
    print("🔬 Disease Detection Results")
    for d in demo_data['detections']:
        print(f"  • {d['filename']:<15} {d['label']:<12} (confidence {d['confidence']})")
    print()
    print("📈 Disease Spread Forecast (Next 7 Days)")
    print("  Infected Fraction by Day:")
    for i, val in enumerate(demo_data['forecast'], 1):
        print(f"    Day {i}: {val}")
    print()
    print("🛠️  Recommendations")
    for rec in demo_data['recommendations']:
        print(f"  • {rec}")
    print()
    print("📊 Sensor Data")
    for k, v in demo_data['sensors'].items():
        print(f"  • {k:<20} {v}")
    print()
    print("=" * 80)
    print()
    print("✅ To start the actual server, run:")
    print("   cd d:\\plant-disease-edge-ai")
    print("   python server.py")
    print()
    print("   Then open your browser to http://localhost:8080")
    print()

if __name__ == "__main__":
    main()
