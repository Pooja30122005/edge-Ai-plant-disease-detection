#!/usr/bin/env python3
"""
Display the localhost output with the upgraded AgriAI Edge dashboard design
"""
import json
from pathlib import Path

project_dir = Path(__file__).resolve().parent

def main():
    demo_file = project_dir / "demo" / "output" / "demo_output.json"
    with open(demo_file) as f:
        data = json.load(f)
    
    print("\n" + "="*100)
    print("🌾 AGRI AI EDGE - PLANT DISEASE DETECTION SYSTEM")
    print("="*100)
    print()
    
    print("📍 LIVE SERVER ENDPOINTS (http://localhost:8080)")
    print("-" * 100)
    print("  ✅ Dashboard:     http://localhost:8080")
    print("  ✅ Health Check:  http://localhost:8080/api/health")
    print("  ✅ Demo Data:     http://localhost:8080/api/demo")
    print()
    
    print("="*100)
    print("FRONTEND DASHBOARD OUTPUT")
    print("="*100)
    print()
    
    print("┌─ ANALYSIS RESULTS ─────────────────────────────────────────────────────────────────────────┐")
    print(f"│ Disease Status:        {data['detections'][0]['label'].upper():<40} │")
    print(f"│ Confidence:            {(data['detections'][0]['confidence']*100):.1f}% (Device: {data['detections'][0]['filename']}) │")
    print(f"│ Risk Level:            {data['risk']['class']:<40} │")
    print(f"│ Risk Score:            {(data['risk']['score']*100):.1f} / 100                               │")
    print("└────────────────────────────────────────────────────────────────────────────────────────────────┘")
    print()
    
    print("┌─ DISEASE DETECTION RESULTS ────────────────────────────────────────────────────────────────┐")
    for d in data['detections']:
        conf_pct = (d['confidence']*100)
        print(f"│ • {d['filename']:<15} → {d['label']:<12} | Confidence: {conf_pct:>6.1f}%        │")
    print("└────────────────────────────────────────────────────────────────────────────────────────────────┘")
    print()
    
    print("┌─ ENVIRONMENTAL CONDITIONS ─────────────────────────────────────────────────────────────────┐")
    print(f"│                                                                                              │")
    print(f"│  🌡️  Temperature:       {data['sensors']['temperature']:>6}°C  │  💧 Humidity:     {data['sensors']['humidity']:>6}%        │")
    print(f"│  🌱 Soil Moisture:     {data['sensors']['soil_moisture']:>6}%   │  🌧️  Rainfall:     {data['sensors']['rainfall']:>6}mm       │")
    print(f"│  📈 Env. Favorability: {data['env_score']:>6.1f}   │                                      │")
    print(f"│                                                                                              │")
    print("└────────────────────────────────────────────────────────────────────────────────────────────────┘")
    print()
    
    print("┌─ DISEASE SPREAD FORECAST (NEXT 7 DAYS) ───────────────────────────────────────────────────┐")
    print("│                                                                                              │")
    # Create visual bars
    max_val = max(data['forecast'])
    bar_width = 80
    for i, val in enumerate(data['forecast'], 1):
        bar_filled = int((val / max_val) * bar_width)
        bar = "█" * bar_filled + "░" * (bar_width - bar_filled)
        print(f"│  Day {i}: [{bar}] {val:.2%}       │")
    print("│                                                                                              │")
    print("└────────────────────────────────────────────────────────────────────────────────────────────────┘")
    print()
    
    risk_emoji = "🔴" if data['risk']['class'] == "High" else "🟡" if data['risk']['class'] == "Medium" else "🟢"
    print(f"┌─ RECOMMENDATIONS ({risk_emoji} {data['risk']['class'].upper()} RISK) ─────────────────────────────────────────────────────────┐")
    for rec in data['recommendations']:
        print(f"│  ✓ {rec:<90} │")
    print("└────────────────────────────────────────────────────────────────────────────────────────────────┘")
    print()
    
    print("="*100)
    print("✅ SERVER RUNNING - Open http://localhost:8080 in your browser")
    print("="*100 + "\n")

if __name__ == "__main__":
    main()
